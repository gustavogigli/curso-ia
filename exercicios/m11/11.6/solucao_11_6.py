import numpy as np
import statsmodels.api as sm

sig = lambda z: 1 / (1 + np.exp(-z))
x = np.array([0, 1, 2, 3, 4, 5, 6, 7.0]); y = np.array([0, 0, 0, 1, 0, 1, 1, 1.0])
X = np.column_stack([np.ones(8), x])

# Ex. 1
b = np.array([-2.0, 0.5])
p = sig(X @ b)
print("Ex. 1: p =", np.round(p, 4))
print("  log-verossimilhança =", round(float(np.sum(y*np.log(p) + (1-y)*np.log(1-p))), 4), "| gradiente =", np.round(X.T @ (y - p), 4))

# Ex. 2: subida do gradiente (sem Hessiana) vs Newton
for lr in [0.01, 0.05, 0.1]:
    b = np.zeros(2); n_it = 0
    while n_it < 100000:
        g = X.T @ (y - sig(X @ b))
        if np.max(np.abs(g)) < 1e-6: break
        b = b + lr * g; n_it += 1
    print(f"Ex. 2: lr={lr}: iterações={n_it} b={np.round(b, 4)}")
b = np.zeros(2); n_it = 0
while True:
    p = sig(X @ b); g = X.T @ (y - p)
    if np.max(np.abs(g)) < 1e-6: break
    b = b + np.linalg.solve(X.T @ np.diag(p*(1-p)) @ X, g); n_it += 1
print(f"Ex. 2: Newton: iterações={n_it} b={np.round(b, 4)}")

# Ex. 3: logit vs modelo de probabilidade linear nos dados de churn
rng = np.random.default_rng(11)
n = 2000
renda = rng.normal(6, 2, n); atrasos = rng.poisson(1.2, n); tarifa = rng.normal(0, 1, n)
z = -2.3 - 0.25 * (renda - 6) + 0.7 * atrasos + 0.5 * tarifa
churn = rng.binomial(1, sig(z))
Xc = sm.add_constant(np.column_stack([renda, atrasos, tarifa]))
lg = sm.Logit(churn, Xc).fit(disp=0)
mpl = sm.OLS(churn, Xc).fit()
fit = mpl.fittedvalues
print("Ex. 3: MPL previsões fora de [0,1]:", int(((fit < 0) | (fit > 1)).sum()), "de", n, "| mín", fit.min().round(3), "máx", fit.max().round(3))
pl = lg.predict(Xc)
efeito_med = np.mean(pl * (1 - pl)) * lg.params[2]
print("Ex. 3: coef. MPL de atrasos:", round(mpl.params[2], 4), "| efeito marginal médio do logit:", round(efeito_med, 4))
print("  statsmodels get_margeff:", lg.get_margeff().margeff.round(4))
