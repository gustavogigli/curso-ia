import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import (confusion_matrix, precision_score, recall_score, f1_score,
                             roc_auc_score, average_precision_score, roc_curve, accuracy_score)

# Matriz de confusão com números: 1.000 empréstimos, 100 viraram inadimplentes
VP, FP, FN, VN = 60, 30, 40, 870
acc = (VP + VN) / 1000
prec = VP / (VP + FP)
rec = VP / (VP + FN)
f1 = 2 * prec * rec / (prec + rec)
print(f"acurácia={acc:.3f} precisão={prec:.3f} recall={rec:.3f} F1={f1:.3f}")
print("modelo bobo (ninguém inadimplente): acurácia =", 900 / 1000)

# AUC à mão: 3 inadimplentes (y=1) e 3 bons pagadores (y=0)
escore_pos = np.array([0.9, 0.7, 0.4])
escore_neg = np.array([0.8, 0.3, 0.2])
pares = [float((p > n) + 0.5 * (p == n)) for p in escore_pos for n in escore_neg]
print("pares:", pares, "-> AUC =", sum(pares) / 9)
y_s = np.array([1, 1, 1, 0, 0, 0]); s = np.r_[escore_pos, escore_neg]
print("roc_auc_score:", round(roc_auc_score(y_s, s), 4))

# Base sintética de crédito com ~7% de inadimplência
rng = np.random.default_rng(5)
n = 20000
renda = rng.lognormal(8.0, 0.5, n)
divida_renda = rng.beta(2, 5, n)
atrasos = rng.poisson(0.4, n)
z = -4.2 + 3.5 * divida_renda + 0.8 * atrasos - 0.0003 * (renda - 3000)
y = rng.binomial(1, 1 / (1 + np.exp(-z)))
X = np.column_stack([renda / 1000, divida_renda, atrasos])
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
m = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
prob = m.predict_proba(X_te)[:, 1]
print("\ntaxa de inadimplência:", y.mean().round(3))
print("acurácia do 'ninguém inadimplente':", round(1 - y_te.mean(), 3))
print("AUC:", round(roc_auc_score(y_te, prob), 3), "| AUC-PR:", round(average_precision_score(y_te, prob), 3))
print("limiar | VP  FP  FN   VN | precisão recall  F1  | custo")
C_FN, C_FP = 10.0, 1.0       # perder um calote custa 10x recusar um bom cliente
for lim in [0.5, 0.3, 0.2, 0.1, 0.05]:
    pred = (prob >= lim).astype(int)
    vn, fp, fn, vp = confusion_matrix(y_te, pred).ravel()
    pr = precision_score(y_te, pred, zero_division=0); rc = recall_score(y_te, pred); f = f1_score(y_te, pred)
    print(f"{lim:5.2f}  | {vp:3d} {fp:4d} {fn:4d} {vn:5d} | {pr:6.3f} {rc:6.3f} {f:6.3f} | {C_FN*fn + C_FP*fp:7.0f}")
