import numpy as np
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score

def gini(contagens):
    p = np.array(contagens) / np.sum(contagens)
    return 1 - np.sum(p ** 2)

def entropia(contagens):
    p = np.array(contagens) / np.sum(contagens)
    p = p[p > 0]
    return -np.sum(p * np.log2(p))

# Nó raiz: 10 clientes, 4 inadimplentes e 6 bons
print("Gini raiz:", gini([4, 6]), "| entropia raiz:", round(entropia([4, 6]), 4))
# Corte "atrasos >= 1": esquerda (sem atraso) 5 clientes (0 inad., 5 bons), direita 5 (4 inad., 1 bom)
esq, dir_ = [0, 5], [4, 1]
g = 5/10 * gini(esq) + 5/10 * gini(dir_)
print("Gini ponderado após o corte:", round(g, 4), "| ganho:", round(gini([4, 6]) - g, 4))
e = 5/10 * entropia(esq) + 5/10 * entropia(dir_)
print("Entropia ponderada:", round(e, 4), "| ganho de informação:", round(entropia([4, 6]) - e, 4))
# Corte ruim: esquerda 5 (2 inad., 3 bons), direita 5 (2 inad., 3 bons)
print("Gini do corte inútil:", gini([2, 3]))

# Dados sintéticos de crédito
rng = np.random.default_rng(21)
n = 3000
div = rng.beta(2, 5, n); atr = rng.poisson(0.5, n); renda = rng.lognormal(1.8, 0.4, n)
z = -2.5 + 3.0 * div + 0.9 * atr - 0.15 * renda + 2.0 * ((div > 0.5) & (atr >= 1))   # interação
y = rng.binomial(1, 1 / (1 + np.exp(-z)))
X = np.column_stack([div, atr, renda]); nomes = ["divida_renda", "atrasos", "renda_mil"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=0)

raso = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X_tr, y_tr)
print("\n" + export_text(raso, feature_names=nomes))
for prof in [2, 4, 6, 10, None]:
    t = DecisionTreeClassifier(max_depth=prof, random_state=0).fit(X_tr, y_tr)
    print(f"max_depth={str(prof):4s} folhas={t.get_n_leaves():4d} AUC treino={roc_auc_score(y_tr, t.predict_proba(X_tr)[:,1]):.3f} AUC teste={roc_auc_score(y_te, t.predict_proba(X_te)[:,1]):.3f}")
t = DecisionTreeClassifier(min_samples_leaf=40, random_state=0).fit(X_tr, y_tr)
print("min_samples_leaf=40: folhas", t.get_n_leaves(), "AUC teste", round(roc_auc_score(y_te, t.predict_proba(X_te)[:,1]), 3))
