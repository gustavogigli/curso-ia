import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score

# Ex. 1
for rho in [0.0, 0.5, 0.9]:
    print(f"Ex. 1: rho={rho}:", {B: round(rho + (1 - rho) / B, 4) for B in [1, 10, 100, 10**6]})

rng = np.random.default_rng(0)
n = 6000
div = rng.beta(2, 5, n); atr = rng.poisson(0.5, n); renda = rng.lognormal(1.8, 0.4, n)
ruido1 = rng.normal(size=n)
z = -3.0 + 3.0 * div + 0.8 * atr - 0.1 * renda + 3.0 * ((div > 0.45) & (atr >= 1)) - 1.0 * (renda > 9)
y = rng.binomial(1, 1 / (1 + np.exp(-z)))
X = np.column_stack([div, atr, renda, ruido1])
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=0)

# Ex. 2: n_estimators e max_features, AUC OOB
for B in [10, 50, 300]:
    for mf in [1, 2, 4]:
        rf = RandomForestClassifier(n_estimators=B, max_features=mf, min_samples_leaf=20, oob_score=True, n_jobs=-1, random_state=0).fit(X_tr, y_tr)
        print(f"Ex. 2: B={B:3d} max_features={mf}: AUC OOB={roc_auc_score(y_tr, rf.oob_decision_function_[:, 1]):.3f} AUC teste={roc_auc_score(y_te, rf.predict_proba(X_te)[:,1]):.3f}")

# Ex. 3: viés da importância por impureza com variável contínua de ruído vs variável binária relevante
rng = np.random.default_rng(1)
n = 4000
bin_rel = rng.integers(0, 2, n)                       # relevante, 2 valores
cont_ruido = rng.normal(size=n)                      # irrelevante, muitos valores
y3 = rng.binomial(1, 1 / (1 + np.exp(-(-0.5 + 1.2 * bin_rel))))
X3 = np.column_stack([bin_rel, cont_ruido])
A, Bt, ya, yb = train_test_split(X3, y3, test_size=0.3, random_state=0)
rf = RandomForestClassifier(n_estimators=300, min_samples_leaf=1, n_jobs=-1, random_state=0).fit(A, ya)
print("Ex. 3: impureza  [relevante, ruído]:", np.round(rf.feature_importances_, 3))
pi = permutation_importance(rf, Bt, yb, scoring="roc_auc", n_repeats=10, random_state=0)
print("  permutação [relevante, ruído]:", np.round(pi.importances_mean, 3))
