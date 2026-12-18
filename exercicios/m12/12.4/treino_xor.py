import random

from autograd import MLP

random.seed(42)
X = [[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]]
Y = [0.0, 1.0, 1.0, 0.0]            # XOR: nenhuma reta separa as classes

rede = MLP(2, [4, 1])
print("parametros:", len(rede.parametros()))

for epoca in range(201):
    previsoes = [rede(x) for x in X]
    perda = sum((p - y) ** 2 for p, y in zip(previsoes, Y)) * (1 / len(X))   # MSE
    for p in rede.parametros():
        p.grad = 0.0
    perda.retropropagar()
    for p in rede.parametros():
        p.dado -= 0.1 * p.grad
    if epoca % 50 == 0:
        print(f"epoca {epoca:3d}  perda = {perda.dado:.4f}")

print("previsoes:", [round(rede(x).dado, 3) for x in X], "alvo:", Y)
