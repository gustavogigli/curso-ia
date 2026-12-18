"""Soluções dos exercícios 2 e 3 do capítulo 11.13 (usa dados_credito.py da mesma pasta)."""
import numpy as np
import xgboost as xgb
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from dados_credito import carregar

df, origem = carregar()
pay = ["PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"]
bill = [f"BILL_AMT{i}" for i in range(1, 7)]
pagto = [f"PAY_AMT{i}" for i in range(1, 7)]
df["atraso_max"] = df[pay].max(axis=1)
df["meses_em_atraso"] = (df[pay] > 0).sum(axis=1)
df["uso_limite"] = df["BILL_AMT1"] / df["LIMIT_BAL"]
df["pago_sobre_fatura"] = df[pagto].sum(axis=1) / df[bill].clip(lower=1).sum(axis=1)
y = df.pop("default")
X_tr, X_te, y_tr, y_te = train_test_split(df, y, test_size=0.2, random_state=42, stratify=y)
yt, ytr = y_te.to_numpy(), y_tr.to_numpy()
cv = StratifiedKFold(3, shuffle=True, random_state=0)


def custo(p, yv, t, c_fn):
    return c_fn * ((p < t) & (yv == 1)).sum() + ((p >= t) & (yv == 0)).sum()


def modelo():
    return xgb.XGBClassifier(n_estimators=200, learning_rate=0.05, max_depth=3, subsample=0.8,
                             colsample_bytree=0.8, n_jobs=-1, random_state=0)


# Exercício 2: custos diferentes
oof = cross_val_predict(modelo(), X_tr, y_tr, cv=cv, method="predict_proba")[:, 1]
prob = modelo().fit(X_tr, y_tr).predict_proba(X_te)[:, 1]
grade = np.linspace(0.02, 0.8, 79)
print("Exercício 2")
for c_fn in [3, 5, 10]:
    t = grade[int(np.argmin([custo(oof, ytr, g, c_fn) for g in grade]))]
    print(f"  c_FN={c_fn:2d}: limiar escolhido no treino={t:.2f} (teórico {1/(1+c_fn):.2f}) | custo no teste={custo(prob, yt, t, c_fn):.0f} | com limiar 0,5={custo(prob, yt, 0.5, c_fn):.0f}")

# Exercício 3: sem variáveis sensíveis e desempenho por grupo
sens = ["SEX", "MARRIAGE"]
sexo_te = X_te["SEX"].to_numpy()
print("Exercício 3")
print(f"  AUC com todas as variáveis: {roc_auc_score(yt, prob):.3f}")
X_tr2, X_te2 = X_tr.drop(columns=sens), X_te.drop(columns=sens)
prob2 = modelo().fit(X_tr2, y_tr).predict_proba(X_te2)[:, 1]
print(f"  AUC sem SEX e MARRIAGE:     {roc_auc_score(yt, prob2):.3f}")
t = grade[int(np.argmin([custo(oof, ytr, g, 5) for g in grade]))]
for s in [1, 2]:
    m = sexo_te == s
    print(f"  SEX={s}: n={m.sum()} inadimplência={yt[m].mean():.3f} AUC={roc_auc_score(yt[m], prob[m]):.3f} taxa de recusa (p >= {t:.2f})={(prob[m] >= t).mean():.3f}")
