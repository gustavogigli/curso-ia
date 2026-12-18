import numpy as np
import xgboost as xgb
import lightgbm as lgb
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score

# Boosting à mão com perda quadrática: 5 pontos, 1 variável, árvores de 1 corte (stumps)
x = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
y = np.array([3.0, 3.5, 6.0, 8.0, 8.5])
F = np.full(5, y.mean()); eta = 0.5
print("F0 =", F[0])

def melhor_stump(x, r):
    melhor = None
    for corte in (x[:-1] + x[1:]) / 2:
        esq, dir_ = r[x <= corte], r[x > corte]
        sse = ((esq - esq.mean())**2).sum() + ((dir_ - dir_.mean())**2).sum()
        if melhor is None or sse < melhor[0]:
            melhor = (sse, corte, esq.mean(), dir_.mean())
    return melhor

for m in range(1, 4):
    r = y - F                                   # resíduo = -gradiente da perda 1/2 (y-F)^2
    sse, corte, v_esq, v_dir = melhor_stump(x, r)
    F = F + eta * np.where(x <= corte, v_esq, v_dir)
    print(f"rodada {m}: resíduos={np.round(r, 3)} corte={corte} folhas=({v_esq:.3f}, {v_dir:.3f}) F={np.round(F, 3)} EQM={np.mean((y-F)**2):.4f}")
ref = GradientBoostingRegressor(n_estimators=3, learning_rate=0.5, max_depth=1, random_state=0).fit(x.reshape(-1, 1), y)
print("sklearn (3 stumps):", np.round(ref.predict(x.reshape(-1, 1)), 3))

# Dados sintéticos de crédito
rng = np.random.default_rng(8)
n = 20000
div = rng.beta(2, 5, n); atr = rng.poisson(0.5, n); renda = rng.lognormal(1.8, 0.4, n); idade = rng.integers(20, 70, n)
ruido = rng.normal(size=(n, 6))
z = (-3.0 + 3.0 * div + 0.8 * atr - 0.1 * renda + 3.0 * ((div > 0.45) & (atr >= 1))
     - 1.0 * (renda > 9) + 0.8 * ((idade < 28) & (div > 0.3)))
y = rng.binomial(1, 1 / (1 + np.exp(-z)))
X = np.column_stack([div, atr, renda, idade, ruido])
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
X_fit, X_val, y_fit, y_val = train_test_split(X_tr, y_tr, test_size=0.2, random_state=1, stratify=y_tr)

mx = xgb.XGBClassifier(n_estimators=1000, learning_rate=0.05, max_depth=3, subsample=0.8,
                       colsample_bytree=0.8, reg_lambda=1.0, eval_metric="auc",
                       early_stopping_rounds=30, random_state=0)
mx.fit(X_fit, y_fit, eval_set=[(X_val, y_val)], verbose=False)
print(f"\nXGBoost : melhor rodada={mx.best_iteration} AUC validação={mx.best_score:.3f} AUC teste={roc_auc_score(y_te, mx.predict_proba(X_te)[:,1]):.3f}")

ml = lgb.LGBMClassifier(n_estimators=1000, learning_rate=0.05, num_leaves=8, subsample=0.8, subsample_freq=1,
                        colsample_bytree=0.8, reg_lambda=1.0, random_state=0, verbose=-1)
ml.fit(X_fit, y_fit, eval_set=[(X_val, y_val)], eval_metric="auc",
       callbacks=[lgb.early_stopping(30, verbose=False)])
print(f"LightGBM: melhor rodada={ml.best_iteration_} AUC validação={ml.best_score_['valid_0']['auc']:.3f} AUC teste={roc_auc_score(y_te, ml.predict_proba(X_te)[:,1]):.3f}")
print("importância (ganho) XGBoost:", np.round(mx.feature_importances_[:4], 3), "ruído somado:", round(float(mx.feature_importances_[4:].sum()), 3))
for lr in [0.5, 0.05]:
    m = xgb.XGBClassifier(n_estimators=300, learning_rate=lr, max_depth=3, random_state=0).fit(X_fit, y_fit)
    print(f"learning_rate={lr}: AUC teste {roc_auc_score(y_te, m.predict_proba(X_te)[:,1]):.3f}")
