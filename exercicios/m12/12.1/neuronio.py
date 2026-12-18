import numpy as np

# Um neuronio: z = w.x + b, depois a ativacao. Exemplo do capitulo:
# prever "inadimplente (1) ou nao (0)" com x = [divida/renda, atraso (meses)]
x = np.array([0.8, 2.0])
w = np.array([1.5, 0.9])
b = -2.5

z = np.dot(w, x) + b
saida = 1 / (1 + np.exp(-z))
print(f"z = {z:.2f}")
print(f"sigmoid(z) = {saida:.4f}  (probabilidade de inadimplencia)")
