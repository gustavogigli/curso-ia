import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score

# Quanto vale a média de B árvores correlacionadas? Var = rho*s2 + (1-rho)*s2/B
s2, rho = 1.0, 0.3
for B in [1, 10, 100, 1000]:
    print(f"B={B:4d}: variância da média = {rho*s2 + (1-rho)*s2/B:.4f}")

# Bootstrap: fração de observações que entram numa amostra
rng = np.random.default_rng(0)
n = 1000
dentro = len(np.unique(rng.integers(0, n, n))) / n
print("fração única no bootstrap:", dentro, "| teoria 1-1/e =", round(1 - np.exp(-1), 4))

# Dados com interação e relação não linear
n = 6000
div = rng.beta(2, 5, n); atr = rng.poisson(0.5, n); renda = rng.lognormal(1.8, 0.4, n)
ruido1 = rng.normal(size=n)                                # variável sem sinal algum
z = -3.0 + 3.0 * div + 0.8 * atr - 0.1 * renda + 3.0 * ((div > 0.45) & (atr >= 1)) - 1.0 * (renda > 9)
y = rng.binomial(1, 1 / (1 + np.exp(-z)))
X = np.column_stack([div, atr, renda, ruido1]); nomes = ["divida_renda", "atrasos", "renda_mil", "ruido"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=0)

arv = DecisionTreeClassifier(random_state=0).fit(X_tr, y_tr)
logit = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
rf = RandomForestClassifier(n_estimators=300, min_samples_leaf=20, oob_score=True,
                            n_jobs=-1, random_state=0).fit(X_tr, y_tr)
auc = lambda m: roc_auc_score(y_te, m.predict_proba(X_te)[:, 1])
print(f"AUC teste: árvore={auc(arv):.3f} logit={auc(logit):.3f} floresta={auc(rf):.3f}")
print("AUC OOB da floresta (sem usar o teste):", round(roc_auc_score(y_tr, rf.oob_decision_function_[:, 1]), 3))

print("\nImportância por impureza (viés a favor de variáveis contínuas):")
for nm, v in zip(nomes, rf.feature_importances_):
    print(f"  {nm:13s} {v:.3f}")
pi = permutation_importance(rf, X_te, y_te, scoring="roc_auc", n_repeats=10, random_state=0)
print("Importância por permutação (queda da AUC no teste):")
for nm, v, d in zip(nomes, pi.importances_mean, pi.importances_std):
    print(f"  {nm:13s} {v:.3f} ± {d:.3f}")
