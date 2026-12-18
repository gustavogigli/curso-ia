import numpy as np
from sklearn.linear_model import Lasso, ElasticNetCV, LassoCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

def soft(b, lam):
    return np.sign(b) * np.maximum(np.abs(b) - lam, 0)

# Ex. 1
b = np.array([2.0, -1.2, 0.9, 0.1])
print("Ex. 1: ridge lam=2:", np.round(b / 3, 3), "| lasso lam=2 -> ", soft(b, 2.0), "| lasso lam=0.5 ->", soft(b, 0.5))

# Ex. 2: trajetória do ridge no exemplo colinear
X = np.array([[1.0, 2.0], [2.0, 4.1], [3.0, 5.9], [4.0, 8.0]])
y = np.array([1.0, 2.1, 2.9, 4.2])
print("Ex. 2: lambda | beta | soma | cond(X'X+lam I)")
for lam in [0, 0.01, 0.1, 1, 10, 100]:
    A = X.T @ X + lam * np.eye(2)
    be = np.linalg.solve(A, X.T @ y)
    print(f"  {lam:6.2f} | {np.round(be, 4)} | {be.sum():.4f} | {np.linalg.cond(A):.1f}")

# Ex. 3: estabilidade da seleção do Lasso em 30 reamostragens (bootstrap)
rng = np.random.default_rng(7)
n, p = 150, 40
Xd = rng.normal(size=(n, p)); beta = np.zeros(p); beta[:4] = [1.5, -1.0, 0.8, 0.5]
yd = Xd @ beta + rng.normal(0, 1.0, n)
cont = np.zeros(p)
for r in range(30):
    i = rng.integers(0, n, n)
    m = make_pipeline(StandardScaler(), LassoCV(cv=5, random_state=0)).fit(Xd[i], yd[i])
    cont += (m[-1].coef_ != 0)
print("Ex. 3: freq. de seleção das 4 verdadeiras:", cont[:4] / 30)
print("  maior freq. entre as 36 falsas:", (cont[4:] / 30).max().round(2), "| média:", (cont[4:] / 30).mean().round(2))
print("  falsas selecionadas em mais de 50% das reamostras:", int((cont[4:] / 30 > 0.5).sum()))
en = make_pipeline(StandardScaler(), ElasticNetCV(l1_ratio=[0.2, 0.5, 0.8, 1.0], cv=5, random_state=0)).fit(Xd, yd)
print("  ElasticNet: l1_ratio escolhido =", en[-1].l1_ratio_, "| não nulos:", int((en[-1].coef_ != 0).sum()))
