import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (average_precision_score, brier_score_loss, confusion_matrix,
                             roc_auc_score)
from sklearn.model_selection import StratifiedKFold, cross_val_predict, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from dados_credito import carregar

df, origem = carregar()
print("Origem dos dados:", origem, "| formato:", df.shape)
print("Taxa de inadimplência:", round(df["default"].mean(), 4))

# Features novas
pay = ["PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"]
bill = [f"BILL_AMT{i}" for i in range(1, 7)]
pagto = [f"PAY_AMT{i}" for i in range(1, 7)]
df["atraso_max"] = df[pay].max(axis=1)
df["meses_em_atraso"] = (df[pay] > 0).sum(axis=1)
df["uso_limite"] = df["BILL_AMT1"] / df["LIMIT_BAL"]
df["pago_sobre_fatura"] = df[pagto].sum(axis=1) / df[bill].clip(lower=1).sum(axis=1)

y = df.pop("default")
X_tr, X_te, y_tr, y_te = train_test_split(df, y, test_size=0.2, random_state=42, stratify=y)
cats = ["SEX", "EDUCATION", "MARRIAGE"]
nums = [c for c in df.columns if c not in cats]

prep_linear = ColumnTransformer([("n", StandardScaler(), nums),
                                 ("c", OneHotEncoder(handle_unknown="ignore"), cats)])
modelos = {
    "Base (sempre a classe mais comum)": DummyClassifier(strategy="prior"),
    "Logit": Pipeline([("p", prep_linear), ("m", LogisticRegression(alpha=1.0, max_iter=2000))]),
    "Random forest": RandomForestClassifier(n_estimators=200, min_samples_leaf=30, n_jobs=-1, random_state=0),
    "XGBoost": xgb.XGBClassifier(n_estimators=400, learning_rate=0.03, max_depth=3, subsample=0.8,
                                 colsample_bytree=0.8, n_jobs=-1, random_state=0),
}

cv = StratifiedKFold(5, shuffle=True, random_state=0)
print("\nAUC em validação cruzada (treino):")
for nome, m in modelos.items():
    s = cross_val_score(m, X_tr, y_tr, cv=cv, scoring="roc_auc")
    print(f"  {nome:36s} {s.mean():.3f} ± {s.std():.3f}")

# Teste aberto uma vez: todos os modelos, mesma divisão
yt = y_te.to_numpy()
probs = {nome: m.fit(X_tr, y_tr).predict_proba(X_te)[:, 1] for nome, m in modelos.items()}
print("\nAUC no teste:")
for nome, p in probs.items():
    print(f"  {nome:36s} {roc_auc_score(yt, p):.3f}")

# IC por bootstrap do AUC do XGBoost e da diferença pareada XGBoost - logit
prob = probs["XGBoost"]
rng = np.random.default_rng(0)
aucs, difs = [], []
for _ in range(500):
    i = rng.integers(0, len(yt), len(yt))
    a = roc_auc_score(yt[i], prob[i])
    aucs.append(a)
    difs.append(a - roc_auc_score(yt[i], probs["Logit"][i]))
print(f"\nXGBoost: AUC={roc_auc_score(yt, prob):.3f} IC95%=[{np.percentile(aucs, 2.5):.3f}, {np.percentile(aucs, 97.5):.3f}]"
      f" | AUC-PR={average_precision_score(yt, prob):.3f} | Brier={brier_score_loss(yt, prob):.3f}")
print(f"Diferença XGBoost - Logit: {np.mean(difs):+.4f} IC95%=[{np.percentile(difs, 2.5):+.4f}, {np.percentile(difs, 97.5):+.4f}]")
final = modelos["XGBoost"]

# Limiar por custo: calote não detectado custa 5x mais que recusar um bom pagador.
# O limiar é escolhido com previsões fora da amostra DO TREINO e só então aplicado ao teste.
C_FN, C_FP = 5.0, 1.0
oof = cross_val_predict(modelos["XGBoost"], X_tr, y_tr, cv=cv, method="predict_proba")[:, 1]
ytr = y_tr.to_numpy()
def custo(p, yv, t):
    return C_FN * ((p < t) & (yv == 1)).sum() + C_FP * ((p >= t) & (yv == 0)).sum()
grade = np.linspace(0.05, 0.8, 76)
t_otimo = grade[int(np.argmin([custo(oof, ytr, t) for t in grade]))]
vn, fp, fn, vp = confusion_matrix(yt, prob >= t_otimo).ravel()
print(f"limiar escolhido no treino (fora da amostra) = {t_otimo:.2f}")
print(f"teste com esse limiar: VP={vp} FP={fp} FN={fn} VN={vn} | custo={custo(prob, yt, t_otimo):.0f}"
      f" | custo com limiar 0,5={custo(prob, yt, 0.5):.0f}")

# Calibração: previsto vs observado por faixa
faixas = pd.cut(prob, [0, 0.1, 0.2, 0.3, 0.5, 1.0])
print("\nCalibração (faixa de probabilidade: previsto médio vs observado):")
print(pd.DataFrame({"p": prob, "y": yt}).groupby(faixas, observed=True).agg(n=("y", "size"), previsto=("p", "mean"), observado=("y", "mean")).round(3).to_string())

pi = permutation_importance(final, X_te, y_te, scoring="roc_auc", n_repeats=5, random_state=0)
top = pd.Series(pi.importances_mean, index=X_te.columns).sort_values(ascending=False).head(6)
print("\nImportância por permutação (queda de AUC):\n", top.round(4).to_string())

# Experimento: sem as variáveis construídas à mão, quem se vira melhor?
brutas = [c for c in X_tr.columns if c not in ("atraso_max", "meses_em_atraso", "uso_limite", "pago_sobre_fatura")]
nums_b = [c for c in brutas if c not in cats]
prep_b = ColumnTransformer([("n", StandardScaler(), nums_b), ("c", OneHotEncoder(handle_unknown="ignore"), cats)])
logit_b = Pipeline([("p", prep_b), ("m", LogisticRegression(alpha=1.0, max_iter=2000))]).fit(X_tr[brutas], y_tr)
xgb_b = xgb.XGBClassifier(n_estimators=400, learning_rate=0.03, max_depth=3, subsample=0.8,
                          colsample_bytree=0.8, n_jobs=-1, random_state=0).fit(X_tr[brutas], y_tr)
print("\nSó com as 23 colunas originais (sem variáveis construídas):")
print(f"  Logit   AUC teste = {roc_auc_score(yt, logit_b.predict_proba(X_te[brutas])[:, 1]):.3f}")
print(f"  XGBoost AUC teste = {roc_auc_score(yt, xgb_b.predict_proba(X_te[brutas])[:, 1]):.3f}")
