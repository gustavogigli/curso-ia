import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder, FunctionTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.inspection import permutation_importance

# Ex. 1
r = np.array([2000.0, 3000.0, 4000.0, 7000.0])
print("Ex. 1: média", r.mean(), "desvio (ddof=0)", round(r.std(), 2), "z =", np.round((r - r.mean()) / r.std(), 3))
print("  StandardScaler:", np.round(StandardScaler().fit_transform(r.reshape(-1, 1)).ravel(), 3))
oh = OneHotEncoder(sparse_output=False).fit(np.array([["SP"], ["RJ"], ["MG"], ["SP"]]))
print("  one-hot:", oh.categories_[0], "\n", oh.transform(np.array([["SP"], ["RJ"], ["MG"], ["SP"]])))

# dados do capítulo
rng = np.random.default_rng(4)
n = 3000
df = pd.DataFrame({
    "renda": rng.lognormal(8.2, 0.6, n).round(0),
    "idade": rng.integers(19, 75, n).astype(float),
    "divida_renda": rng.beta(2, 5, n),
    "escolaridade": rng.choice(["medio", "superior", "pos"], n, p=[0.5, 0.4, 0.1]),
    "estado": rng.choice(["SP", "RJ", "MG", "BA", "RS"], n),
})
df.loc[rng.random(n) < 0.08, "renda"] = np.nan
df.loc[rng.random(n) < 0.03, "escolaridade"] = np.nan
z = (-3.0 + 5.0 * df["divida_renda"] - 0.0001 * df["renda"].fillna(4000)
     + 0.4 * (df["escolaridade"] == "medio") + 0.3 * (df["estado"] == "BA"))
df["inadimplente"] = rng.binomial(1, 1 / (1 + np.exp(-z)))
X, y = df.drop(columns="inadimplente"), df["inadimplente"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
num = ["renda", "idade", "divida_renda"]; cat = ["escolaridade", "estado"]
cat_pipe = Pipeline([("imp", SimpleImputer(strategy="most_frequent")), ("oh", OneHotEncoder(handle_unknown="ignore"))])

# Ex. 2: logit vs floresta no mesmo pré-processamento
prep_lin = ColumnTransformer([("n", Pipeline([("i", SimpleImputer(strategy="median")), ("s", StandardScaler())]), num), ("c", cat_pipe, cat)])
prep_arv = ColumnTransformer([("n", SimpleImputer(strategy="median"), num), ("c", cat_pipe, cat)])
for nome, p in [("logit", Pipeline([("p", prep_lin), ("m", LogisticRegression(alpha=10, max_iter=1000))])),
                ("floresta", Pipeline([("p", prep_arv), ("m", RandomForestClassifier(n_estimators=200, min_samples_leaf=30, n_jobs=2, random_state=0))]))]:
    s = cross_val_score(p, X_tr, y_tr, cv=5, scoring="roc_auc")
    print(f"Ex. 2: {nome:9s} AUC cv = {s.mean():.3f} ± {s.std():.3f}")

# Ex. 3: log da renda + indicador de faltante + importância por permutação nas colunas originais
prep3 = ColumnTransformer([
    ("renda", Pipeline([("i", SimpleImputer(strategy="median", add_indicator=True)),
                        ("l", FunctionTransformer(np.log1p, feature_names_out="one-to-one")), ("s", StandardScaler())]), ["renda"]),
    ("n", Pipeline([("i", SimpleImputer(strategy="median")), ("s", StandardScaler())]), ["idade", "divida_renda"]),
    ("c", cat_pipe, cat)])
pipe3 = Pipeline([("p", prep3), ("m", LogisticRegression(alpha=10, max_iter=1000))]).fit(X_tr, y_tr)
from sklearn.metrics import roc_auc_score
print("Ex. 3: AUC teste:", round(roc_auc_score(y_te, pipe3.predict_proba(X_te)[:, 1]), 3))
pi = permutation_importance(pipe3, X_te, y_te, scoring="roc_auc", n_repeats=10, random_state=0)
for nome, v in sorted(zip(X_te.columns, pi.importances_mean), key=lambda t: -t[1]):
    print(f"  {nome:13s} {v:.4f}")
