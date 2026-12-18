import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures

f_real = lambda x: np.sin(2 * np.pi * x)
rng = np.random.default_rng(1)

def modelo(grau):
    return make_pipeline(PolynomialFeatures(grau, include_bias=False), LinearRegression())

def amostra(n, sigma):
    x = rng.uniform(0, 1, n)
    return x.reshape(-1, 1), f_real(x) + rng.normal(0, sigma, n)

# Ex. 1: o piso do EQM é sigma^2
for sigma in [0.3, 0.6]:
    Xt, yt = amostra(2000, sigma); Xv, yv = amostra(2000, sigma)
    m = modelo(5).fit(Xt, yt)
    print(f"Ex. 1: sigma={sigma}: sigma^2={sigma**2:.2f} EQM validação grau 5 = {np.mean((yv - m.predict(Xv))**2):.4f}")

# Ex. 2: variância cai com n (grau 9, x0 = 0,25)
x0 = np.array([[0.25]])
for n in [40, 400]:
    preds = [modelo(9).fit(*amostra(n, 0.3)).predict(x0)[0] for _ in range(300)]
    print(f"Ex. 2: n={n:3d}: variância = {np.var(preds):.4f}")

# Ex. 3: viés² e variância integrados no grid, graus 1 a 12
grid = np.linspace(0.02, 0.98, 49).reshape(-1, 1)
graus = range(1, 13)
vies2, var = [], []
for g in graus:
    P = np.array([modelo(g).fit(*amostra(40, 0.3)).predict(grid) for _ in range(200)])
    vies2.append(np.mean((P.mean(axis=0) - f_real(grid[:, 0]))**2))
    var.append(np.mean(P.var(axis=0)))
tot = np.array(vies2) + np.array(var) + 0.09
print("Ex. 3: grau | viés² | variância | total")
for g, b, v, t in zip(graus, vies2, var, tot):
    print(f"  {g:2d} | {b:.4f} | {v:.4f} | {t:.4f}")
print("  grau com menor erro total:", list(graus)[int(np.argmin(tot))])
plt.plot(list(graus), vies2, label="viés²"); plt.plot(list(graus), var, label="variância")
plt.plot(list(graus), tot, label="erro total (com σ²)"); plt.xlabel("grau"); plt.legend()
plt.savefig("vies_variancia.png", dpi=120)
