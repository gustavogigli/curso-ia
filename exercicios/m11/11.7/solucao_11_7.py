import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, roc_curve, precision_recall_curve, f1_score

# Ex. 1
VP, FP, FN, VN = 45, 15, 30, 910
n = VP + FP + FN + VN
prec, rec = VP / (VP + FP), VP / (VP + FN)
print(f"Ex. 1: acurácia={(VP+VN)/n:.4f} precisão={prec:.4f} recall={rec:.4f} F1={2*prec*rec/(prec+rec):.4f} especificidade={VN/(VN+FP):.4f}")
print("  base de 'ninguém inadimplente': acurácia =", (FP + VN) / n)

# Ex. 2: AUC à mão com empates
pos = np.array([0.8, 0.6, 0.6, 0.3]); neg = np.array([0.7, 0.6, 0.2, 0.1, 0.1])
pares = [(p > q) + 0.5 * (p == q) for p in pos for q in neg]
print("Ex. 2: pares =", len(pares), "soma =", sum(pares), "AUC =", sum(pares) / len(pares))
y = np.r_[np.ones(4), np.zeros(5)]; s = np.r_[pos, neg]
print("  roc_auc_score =", round(roc_auc_score(y, s), 4))

# Ex. 3: mesma base do capítulo
rng = np.random.default_rng(5)
N = 20000
renda = rng.lognormal(8.0, 0.5, N); divida_renda = rng.beta(2, 5, N); atrasos = rng.poisson(0.4, N)
z = -4.2 + 3.5 * divida_renda + 0.8 * atrasos - 0.0003 * (renda - 3000)
yy = rng.binomial(1, 1 / (1 + np.exp(-z)))
X = np.column_stack([renda / 1000, divida_renda, atrasos])
X_tr, X_te, y_tr, y_te = train_test_split(X, yy, test_size=0.3, random_state=0, stratify=yy)
prob = LogisticRegression(max_iter=1000).fit(X_tr, y_tr).predict_proba(X_te)[:, 1]
grade = np.linspace(0.01, 0.9, 90)
def custo(t, cfn): return cfn * ((prob < t) & (y_te == 1)).sum() + ((prob >= t) & (y_te == 0)).sum()
for cfn in [10, 20]:
    c = [custo(t, cfn) for t in grade]
    print(f"Ex. 3: custo FN={cfn}: limiar ótimo = {grade[int(np.argmin(c))]:.2f} custo = {min(c)} (limiar 0,5: {custo(0.5, cfn)})")
f1s = [f1_score(y_te, prob >= t) for t in grade]
print(f"  limiar que maximiza F1: {grade[int(np.argmax(f1s))]:.2f} (F1 = {max(f1s):.3f})")
auc = roc_auc_score(y_te, prob)
fpr, tpr, _ = roc_curve(y_te, prob)
print(f"  AUC={auc:.3f} Gini={2*auc-1:.3f} KS={np.max(tpr - fpr):.3f}")
