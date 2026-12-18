import math

import numpy as np


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def d_sigmoid(z):
    s = sigmoid(z)
    return s * (1 - s)


def d_tanh(z):
    return 1 - np.tanh(z) ** 2


def relu(z):
    return np.maximum(0.0, z)


def d_relu(z):
    return (z > 0).astype(float)


def gelu(z):
    # Phi(z) = probabilidade acumulada da normal padrao, via funcao erro
    phi = 0.5 * (1 + np.vectorize(math.erf)(z / math.sqrt(2)))
    return z * phi


def d_gelu(z):
    phi = 0.5 * (1 + np.vectorize(math.erf)(z / math.sqrt(2)))
    pdf = np.exp(-0.5 * z**2) / math.sqrt(2 * math.pi)
    return phi + z * pdf


z = np.array([-3.0, -1.0, 0.0, 1.0, 3.0])
funcoes = {
    "sigmoid": (sigmoid, d_sigmoid),
    "tanh": (np.tanh, d_tanh),
    "relu": (relu, d_relu),
    "gelu": (gelu, d_gelu),
}

print("z          ", np.round(z, 1))
for nome, (f, df) in funcoes.items():
    print(f"{nome:8s} f ", np.round(f(z), 4))
    print(f"{nome:8s} f'", np.round(df(z), 4))

# Conferencia: derivada analitica contra diferenca finita (f(z+h)-f(z-h))/2h
h = 1e-5
for nome, (f, df) in funcoes.items():
    numerica = (f(z + h) - f(z - h)) / (2 * h)
    erro = np.max(np.abs(numerica - df(z)))
    print(f"{nome:8s} erro maximo da derivada: {erro:.2e}")
