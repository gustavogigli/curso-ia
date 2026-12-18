import numpy as np
import statsmodels.api as sm
from sklearn.linear_model import LogisticRegression

def sigmoide(z):
    return 1 / (1 + np.exp(-z))

# 8 clientes, uma variável (atrasos nos últimos 12 meses), y=1 se saiu do banco
x = np.array([0, 1, 2, 3, 4, 5, 6, 7.0])
y = np.array([0, 0, 0, 1, 0, 1, 1, 1.0])
X = np.column_stack([np.ones(len(x)), x])
b = np.zeros(2)
p = sigmoide(X @ b)
ll = np.sum(y * np.log(p) + (1 - y) * np.log(1 - p))
grad = X.T @ (y - p)
W = np.diag(p * (1 - p))
H = X.T @ W @ X
print("p =", p, "| log-verossimilhança =", round(ll, 4))
print("gradiente X'(y-p) =", grad)
print("X'WX =\n", H)
print("passo de Newton:", np.linalg.solve(H, grad))

# Newton-Raphson completo, a partir de b = 0
for it in range(6):
    p = sigmoide(X @ b)
    b = b + np.linalg.solve(X.T @ np.diag(p*(1-p)) @ X, X.T @ (y - p))
    print(f"Newton {it+1}: b = {np.round(b, 4)}")

# Churn sintético: 2.000 clientes
rng = np.random.default_rng(11)
n = 2000
renda = rng.normal(6, 2, n)            # renda em R$ mil
atrasos = rng.poisson(1.2, n)
tarifa = rng.normal(0, 1, n)
z = -2.3 - 0.25 * (renda - 6) + 0.7 * atrasos + 0.5 * tarifa
churn = rng.binomial(1, sigmoide(z))
Xc = np.column_stack([renda, atrasos, tarifa])
print("\ntaxa de churn:", churn.mean().round(3))

sm_res = sm.Logit(churn, sm.add_constant(Xc)).fit(disp=0)
print("statsmodels (EMV):", np.round(sm_res.params, 3), "| EP:", np.round(sm_res.bse, 3))

skl0 = LogisticRegression(alpha=0, max_iter=1000).fit(Xc, churn)
print("sklearn alpha=0  :", np.round(np.r_[skl0.intercept_, skl0.coef_[0]], 3))
skl1 = LogisticRegression(max_iter=1000).fit(Xc, churn)       # padrão: alpha=1.0
print("sklearn padrão   :", np.round(np.r_[skl1.intercept_, skl1.coef_[0]], 3))
skl_big = LogisticRegression(alpha=50, max_iter=1000).fit(Xc, churn)
print("sklearn alpha=50 :", np.round(np.r_[skl_big.intercept_, skl_big.coef_[0]], 3))
print("odds ratio de 1 atraso a mais:", round(float(np.exp(sm_res.params[2])), 3))
