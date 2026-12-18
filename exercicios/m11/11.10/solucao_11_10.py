import numpy as np
import xgboost as xgb
import lightgbm as lgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score

x = np.array([1.0, 2.0, 3.0, 4.0, 5.0]); y = np.array([3.0, 3.5, 6.0, 8.0, 8.5])
# Ex. 1: resíduos da rodada 2 à mão (F1 após rodada 1 com eta=0,5)
F1 = np.array([4.525, 4.525, 6.65, 6.65, 6.65])
print("Ex. 1: resíduos rodada 2:", np.round(y - F1, 3))
print("  corte 3,5: esquerda", np.round((y - F1)[:3].mean(), 4), "direita", np.round((y - F1)[3:].mean(), 4), "-> F2 =", np.round(F1 + 0.5 * np.where(x <= 3.5, (y - F1)[:3].mean(), (y - F1)[3:].mean()), 3))

# Ex. 3: pesos das folhas com lambda
F0 = y.mean(); g = F0 - y; h = np.ones(5)       # perda quadrática: g = F - y, h = 1
esq = x <= 2.5
for lam in [0, 1, 5]:
    wl = -g[esq].sum() / (h[esq].sum() + lam); wr = -g[~esq].sum() / (h[~esq].sum() + lam)
    GL, GR, HL, HR = g[esq].sum(), g[~esq].sum(), h[esq].sum(), h[~esq].sum()
    ganho = 0.5 * (GL**2/(HL+lam) + GR**2/(HR+lam) - (GL+GR)**2/(HL+HR+lam))
    m = xgb.XGBRegressor(n_estimators=1, max_depth=1, learning_rate=1.0, reg_lambda=lam, base_score=F0,
                         min_child_weight=0, gamma=0, tree_method="exact").fit(x.reshape(-1, 1), y)
    print(f"Ex. 3: lambda={lam}: w_esq={wl:.4f} w_dir={wr:.4f} ganho={ganho:.4f} | xgboost prevê {np.round(m.predict(x.reshape(-1,1)) - F0, 4)}")

# Ex. 2: learning_rate x early stopping
rng = np.random.default_rng(8)
n = 20000
div = rng.beta(2, 5, n); atr = rng.poisson(0.5, n); renda = rng.lognormal(1.8, 0.4, n); idade = rng.integers(20, 70, n)
ruido = rng.normal(size=(n, 6))
z = (-3.0 + 3.0 * div + 0.8 * atr - 0.1 * renda + 3.0 * ((div > 0.45) & (atr >= 1))
     - 1.0 * (renda > 9) + 0.8 * ((idade < 28) & (div > 0.3)))
yy = rng.binomial(1, 1 / (1 + np.exp(-z)))
X = np.column_stack([div, atr, renda, idade, ruido])
X_tr, X_te, y_tr, y_te = train_test_split(X, yy, test_size=0.25, random_state=0, stratify=yy)
X_fit, X_val, y_fit, y_val = train_test_split(X_tr, y_tr, test_size=0.2, random_state=1, stratify=y_tr)
for lr in [0.3, 0.1, 0.03]:
    m = xgb.XGBClassifier(n_estimators=2000, learning_rate=lr, max_depth=3, subsample=0.8, colsample_bytree=0.8,
                          eval_metric="auc", early_stopping_rounds=30, random_state=0, n_jobs=2)
    m.fit(X_fit, y_fit, eval_set=[(X_val, y_val)], verbose=False)
    print(f"Ex. 2: eta={lr}: rodadas={m.best_iteration:4d} AUC val={m.best_score:.4f} AUC teste={roc_auc_score(y_te, m.predict_proba(X_te)[:,1]):.4f}")
