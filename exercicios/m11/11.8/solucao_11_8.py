import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import roc_auc_score

def gini(c):
    p = np.array(c) / np.sum(c); return 1 - np.sum(p**2)
def entropia(c):
    p = np.array(c) / np.sum(c); p = p[p > 0]; return -np.sum(p * np.log2(p))

# Ex. 1
for c in [[30, 70], [50, 50], [0, 100]]:
    print(f"Ex. 1: {c}: Gini={gini(c):.4f} entropia={entropia(c):.4f}")
# nó com 100 clientes (40 inad.). Corte A: (35,5)|(5,55)  Corte B: (20,30)|(20,30)... 
pai = [40, 60]
A = (40/100) * gini([35, 5]) + (60/100) * gini([5, 55])
B = (50/100) * gini([30, 20]) + (50/100) * gini([10, 40])
print(f"  Gini pai={gini(pai):.4f} | corte A={A:.4f} (ganho {gini(pai)-A:.4f}) | corte B={B:.4f} (ganho {gini(pai)-B:.4f})")

# dados do capítulo
rng = np.random.default_rng(21)
n = 3000
div = rng.beta(2, 5, n); atr = rng.poisson(0.5, n); renda = rng.lognormal(1.8, 0.4, n)
z = -2.5 + 3.0 * div + 0.9 * atr - 0.15 * renda + 2.0 * ((div > 0.5) & (atr >= 1))
y = rng.binomial(1, 1 / (1 + np.exp(-z)))
X = np.column_stack([div, atr, renda])
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=0)

# Ex. 2: poda por custo-complexidade
caminho = DecisionTreeClassifier(random_state=0).cost_complexity_pruning_path(X_tr, y_tr)
alphas = np.unique(np.round(caminho.ccp_alphas, 5))
cand = alphas[(alphas > 0)][::max(1, len(alphas) // 12)]
res = []
for a in cand:
    s = cross_val_score(DecisionTreeClassifier(ccp_alpha=a, random_state=0), X_tr, y_tr, cv=5, scoring="roc_auc").mean()
    res.append((s, a))
s, a = max(res)
t = DecisionTreeClassifier(ccp_alpha=a, random_state=0).fit(X_tr, y_tr)
print(f"Ex. 2: melhor ccp_alpha={a} AUC cv={s:.3f} folhas={t.get_n_leaves()} AUC teste={roc_auc_score(y_te, t.predict_proba(X_te)[:,1]):.3f}")

# Ex. 3: melhor corte de uma variável numérica por Gini
def melhor_corte(x, y):
    ordem = np.argsort(x); xs, ys = x[ordem], y[ordem]
    melhor = (np.inf, None)
    for i in range(1, len(xs)):
        if xs[i] == xs[i-1]: continue
        e, d = ys[:i], ys[i:]
        imp = (len(e) * gini([(e == 0).sum(), (e == 1).sum()]) + len(d) * gini([(d == 0).sum(), (d == 1).sum()])) / len(ys)
        if imp < melhor[0]: melhor = (imp, (xs[i] + xs[i-1]) / 2)
    return melhor
for j, nome in enumerate(["divida_renda", "atrasos", "renda"]):
    imp, corte = melhor_corte(X_tr[:, j], y_tr)
    print(f"Ex. 3: {nome:13s} corte={corte:.4f} Gini ponderado={imp:.4f}")
raiz = DecisionTreeClassifier(max_depth=1, random_state=0).fit(X_tr, y_tr)
print("  sklearn, raiz:", ["divida_renda", "atrasos", "renda"][raiz.tree_.feature[0]], round(raiz.tree_.threshold[0], 4))
