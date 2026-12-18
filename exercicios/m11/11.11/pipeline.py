import numpy as np
import pandas as pd
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.feature_selection import SelectKBest, f_classif

rng = np.random.default_rng(4)
n = 3000
df = pd.DataFrame({
    "renda": rng.lognormal(8.2, 0.6, n).round(0),
    "idade": rng.integers(19, 75, n).astype(float),
    "divida_renda": rng.beta(2, 5, n),
    "escolaridade": rng.choice(["medio", "superior", "pos"], n, p=[0.5, 0.4, 0.1]),
    "estado": rng.choice(["SP", "RJ", "MG", "BA", "RS"], n),
})
df.loc[rng.random(n) < 0.08, "renda"] = np.nan             # renda faltante
df.loc[rng.random(n) < 0.03, "escolaridade"] = np.nan
z = (-3.0 + 5.0 * df["divida_renda"] - 0.0001 * df["renda"].fillna(4000)
     + 0.4 * (df["escolaridade"] == "medio") + 0.3 * (df["estado"] == "BA"))
df["inadimplente"] = rng.binomial(1, 1 / (1 + np.exp(-z)))
print(df.head(3).to_string())
print("\nfaltantes:\n", df.isna().sum().to_string())

X, y = df.drop(columns="inadimplente"), df["inadimplente"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)

num = ["renda", "idade", "divida_renda"]
cat = ["escolaridade", "estado"]
prep = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("esc", StandardScaler())]), num),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), cat),
])
pipe = Pipeline([("prep", prep), ("modelo", LogisticRegression(max_iter=1000))])

auc = cross_val_score(pipe, X_tr, y_tr, cv=5, scoring="roc_auc")
print("\nAUC por dobra:", np.round(auc, 3), "média", auc.mean().round(3))
grade = GridSearchCV(pipe, {"modelo__alpha": [1, 10, 100, 1000]}, cv=5, scoring="roc_auc").fit(X_tr, y_tr)
print("melhor alpha:", grade.best_params_, "AUC cv:", round(grade.best_score_, 3))
print("AUC teste:", round(grade.score(X_te, y_te), 3))
print("nomes das colunas finais:", list(grade.best_estimator_["prep"].get_feature_names_out())[:8], "...")

joblib.dump(grade.best_estimator_, "modelo_credito.joblib")
novo = pd.DataFrame({"renda": [3200.0], "idade": [34.0], "divida_renda": [0.62],
                     "escolaridade": ["medio"], "estado": ["PR"]})   # PR nunca apareceu no treino
carregado = joblib.load("modelo_credito.joblib")
print("probabilidade de inadimplência do novo cliente:", carregado.predict_proba(novo)[0, 1].round(3))

# Vazamento: seleção de variáveis com ruído puro, fora e dentro do pipeline
Xr = rng.normal(size=(100, 500)); yr = rng.integers(0, 2, 100)
sel = SelectKBest(f_classif, k=10).fit(Xr, yr)            # escolhe as 10 "melhores" olhando TODOS os y
vaz = cross_val_score(LogisticRegression(max_iter=1000), sel.transform(Xr), yr, cv=5, scoring="roc_auc").mean()
ok = cross_val_score(Pipeline([("s", SelectKBest(f_classif, k=10)), ("m", LogisticRegression(max_iter=1000))]),
                     Xr, yr, cv=5, scoring="roc_auc").mean()
print(f"\nruído puro, AUC com vazamento: {vaz:.3f} | com pipeline: {ok:.3f}")
