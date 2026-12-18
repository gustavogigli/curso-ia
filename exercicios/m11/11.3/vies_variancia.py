import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_squared_error

def f_real(x):                       # a "verdade" que o modelo não conhece
    return np.sin(2 * np.pi * x)

SIGMA = 0.3                          # desvio do ruído; sigma^2 = 0,09 é o erro irredutível
rng = np.random.default_rng(1)

def amostra(n):
    x = rng.uniform(0, 1, n)
    return x.reshape(-1, 1), f_real(x) + rng.normal(0, SIGMA, n)

# 1) Treino / validação / teste: 60/20/20
X, y = amostra(300)
X_tr, X_tmp, y_tr, y_tmp = train_test_split(X, y, test_size=0.4, random_state=0)
X_va, X_te, y_va, y_te = train_test_split(X_tmp, y_tmp, test_size=0.5, random_state=0)
print("tamanhos:", len(X_tr), len(X_va), len(X_te))

def modelo(grau):
    return make_pipeline(PolynomialFeatures(grau, include_bias=False), LinearRegression())

print("grau | EQM treino | EQM validação")
melhor = None
for grau in [1, 2, 3, 5, 9, 12]:
    m = modelo(grau).fit(X_tr, y_tr)
    e_tr = mean_squared_error(y_tr, m.predict(X_tr))
    e_va = mean_squared_error(y_va, m.predict(X_va))
    print(f"{grau:4d} | {e_tr:10.4f} | {e_va:10.4f}")
    if melhor is None or e_va < melhor[1]:
        melhor = (grau, e_va)
print("grau escolhido na validação:", melhor[0])
m = modelo(melhor[0]).fit(np.vstack([X_tr, X_va]), np.concatenate([y_tr, y_va]))
print("EQM no teste (aberto uma vez):", round(mean_squared_error(y_te, m.predict(X_te)), 4))

# 2) Decomposição viés-variância no ponto x0 = 0,25 com 500 amostras de treino de n=40
x0 = np.array([[0.25]])
print("\nverdade em x0:", round(float(f_real(0.25)), 4), "| sigma^2 =", SIGMA**2)
print("grau | viés^2 | variância | sigma^2 | soma | EQM direto")
for grau in [1, 3, 9]:
    preds, erros = [], []
    for _ in range(500):
        Xs, ys = amostra(40)
        p = modelo(grau).fit(Xs, ys).predict(x0)[0]
        preds.append(p)
        y_novo = f_real(0.25) + rng.normal(0, SIGMA)
        erros.append((y_novo - p) ** 2)
    preds = np.array(preds)
    vies2 = (preds.mean() - f_real(0.25)) ** 2
    var = preds.var()
    print(f"{grau:4d} | {vies2:6.4f} | {var:9.4f} | {SIGMA**2:7.4f} | {vies2+var+SIGMA**2:.4f} | {np.mean(erros):.4f}")
