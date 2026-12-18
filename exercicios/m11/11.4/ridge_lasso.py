import numpy as np
from sklearn.linear_model import LinearRegression, Lasso, LassoCV, RidgeCV
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error

# Ridge à mão em dados minúsculos
X = np.array([[1.0, 2.0], [2.0, 4.1], [3.0, 5.9], [4.0, 8.0]])   # colunas quase colineares
y = np.array([1.0, 2.1, 2.9, 4.2])
for lam in [0, 1, 10]:
    b = np.linalg.solve(X.T @ X + lam * np.eye(2), X.T @ y)
    print(f"lambda = {lam:2d}: beta = {np.round(b, 4)}")

# Soft-threshold (Lasso com X ortonormal): beta_lasso = sinal(b) * max(|b| - lam, 0)
def soft(b, lam):
    return np.sign(b) * np.maximum(np.abs(b) - lam, 0)
b_mqo = np.array([3.0, 1.0, -0.4, 0.2])
print("MQO:", b_mqo)
print("Ridge (fator 1/(1+lam), lam=0,5):", np.round(b_mqo / 1.5, 3))
print("Lasso (soft, lam=0,5):", soft(b_mqo, 0.5))

# Dados: prever a inflação do mês seguinte com 40 indicadores, só 4 relevantes
rng = np.random.default_rng(7)
n, p = 150, 40
Xd = rng.normal(size=(n, p))
beta = np.zeros(p); beta[:4] = [1.5, -1.0, 0.8, 0.5]
yd = Xd @ beta + rng.normal(0, 1.0, n)
X_tr, X_te, y_tr, y_te = train_test_split(Xd, yd, test_size=0.4, random_state=0)

mqo = LinearRegression().fit(X_tr, y_tr)
ridge = make_pipeline(StandardScaler(), RidgeCV(alphas=np.logspace(-2, 3, 30))).fit(X_tr, y_tr)
lasso = make_pipeline(StandardScaler(), LassoCV(cv=5, random_state=0)).fit(X_tr, y_tr)
for nome, m in [("MQO", mqo), ("Ridge", ridge), ("Lasso", lasso)]:
    print(f"{nome:6s} EQM teste = {mean_squared_error(y_te, m.predict(X_te)):.3f}")
print("alpha do Lasso escolhido:", round(lasso[-1].alpha_, 4))
coef = lasso[-1].coef_
print("coeficientes não nulos do Lasso:", int((coef != 0).sum()), "de", p)
print("posições:", np.flatnonzero(coef))

print("\nCaminho do Lasso: alpha -> nº de coeficientes não nulos")
Xp = StandardScaler().fit_transform(X_tr)
for a in [1.0, 0.5, 0.2, 0.1, 0.05, 0.01]:
    print(f"{a:5.2f} -> {int((Lasso(alpha=a).fit(Xp, y_tr).coef_ != 0).sum())}")
