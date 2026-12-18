import numpy as np

# 2 exemplos (linhas), 3 variaveis (colunas)
X = np.array([[1.0, 0.0, 2.0],
              [0.0, 1.0, 1.0]])

W1 = np.array([[1.0, -1.0],
               [0.0, 2.0],
               [1.0, 0.5]])          # (3 entradas -> 2 neuronios ocultos)
b1 = np.array([0.5, -1.0])

W2 = np.array([[1.0],
               [2.0]])               # (2 ocultos -> 1 saida)
b2 = np.array([-1.0])

Z1 = X @ W1 + b1                     # (2,3) @ (3,2) + (2,) -> (2,2)
A1 = np.maximum(0.0, Z1)             # ReLU
Z2 = A1 @ W2 + b2                    # (2,2) @ (2,1) + (1,) -> (2,1)
A2 = 1 / (1 + np.exp(-Z2))           # sigmoid

print("Z1 =\n", Z1)
print("A1 =\n", A1)
print("Z2 =\n", Z2)
print("A2 =\n", np.round(A2, 4))
print("formas:", X.shape, W1.shape, Z1.shape, W2.shape, Z2.shape)

# Contagem de parametros de uma rede maior: 784 -> 128 -> 10
camadas = [784, 128, 10]
total = sum(a * b + b for a, b in zip(camadas[:-1], camadas[1:]))
print("parametros de 784-128-10:", total)

# Softmax: transforma 3 pontuacoes (logits) em 3 probabilidades que somam 1
z = np.array([2.0, 1.0, 0.1])
p = np.exp(z - z.max()) / np.exp(z - z.max()).sum()   # subtrair o maximo evita overflow
print("softmax([2, 1, 0.1]) =", np.round(p, 4), "| soma =", p.sum().round(4))
print("com z + 1000 (mesmo resultado):", np.round(np.exp((z + 1000) - (z + 1000).max()) / np.exp((z + 1000) - (z + 1000).max()).sum(), 4))
