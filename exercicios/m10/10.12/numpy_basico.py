# Capítulo 10.12 (parte 1): arrays, vetorização, broadcasting. Rode com: python numpy_basico.py
import time

import numpy as np

precos = np.array([38.42, 38.90, 37.85, 39.10, 40.25])
print(precos, precos.dtype, precos.shape)

# Vetorização: a operação vale para o array inteiro
retornos = precos[1:] / precos[:-1] - 1
print(np.round(retornos * 100, 2))
log_ret = np.diff(np.log(precos))
print("soma dos log-retornos:", round(log_ret.sum(), 4), "= log(P_final/P_inicial):", round(np.log(precos[-1] / precos[0]), 4))
print("média:", precos.mean().round(3), "desvio (amostral):", precos.std(ddof=1).round(3))

# Máscara booleana
print(precos[precos > 39])
print("dias de queda:", (retornos < 0).sum())

# Matriz e eixos: 3 ativos (colunas) em 4 dias (linhas)
r = np.array([[0.01, 0.02, -0.01],
              [0.00, -0.01, 0.02],
              [0.02, 0.01, 0.00],
              [-0.01, 0.03, 0.01]])
print(r.shape, r.mean(axis=0), r.mean(axis=1))

# Broadcasting: subtrair a média de cada coluna (centralizar)
centrado = r - r.mean(axis=0)
print(np.allclose(centrado.mean(axis=0), 0))

# Covariância e carteira
cov = np.cov(r, rowvar=False)
pesos = np.array([0.5, 0.3, 0.2])
var_carteira = pesos @ cov @ pesos
print("variância da carteira:", round(float(var_carteira), 6), "desvio:", round(float(np.sqrt(var_carteira)), 4))

# Velocidade: laço Python x vetorizado
rng = np.random.default_rng(seed=1)
x = rng.normal(size=1_000_000)
t0 = time.perf_counter()
soma = 0.0
for v in x:
    soma += v * v
t_laco = time.perf_counter() - t0
t0 = time.perf_counter()
soma_np = float(x @ x)
t_np = time.perf_counter() - t0
print("mesmo resultado:", np.isclose(soma, soma_np), "| laço mais lento que NumPy:", t_laco > t_np)
