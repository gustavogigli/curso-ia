import numpy as np

# ---------- Parte 1: regressao linear por gradiente descendente (MSE) ----------
x = np.array([1.0, 2.0, 3.0])
y = np.array([2.0, 3.0, 5.0])


def treinar(lr, passos, w=0.0, b=0.0, mostrar=-1):
    n = len(x)
    for t in range(passos + 1):
        erro = (w * x + b) - y
        perda = np.mean(erro**2)
        if t <= mostrar:
            print(f"passo {t}: w={w:.4f} b={b:.4f} perda={perda:.4f}")
        gw = 2 / n * np.sum(erro * x)      # dL/dw
        gb = 2 / n * np.sum(erro)          # dL/db
        w, b = w - lr * gw, b - lr * gb
    return w, b, perda


print("--- 3 passos com lr = 0.1 ---")
treinar(0.1, 3, mostrar=3)
w, b, perda = treinar(0.1, 500)
print(f"apos 500 passos: w={w:.4f} b={b:.4f} perda={perda:.4f}")
print("solucao fechada (MQO):", np.round(np.polyfit(x, y, 1), 4))

print("--- efeito da taxa de aprendizado, 20 passos ---")
for lr in (0.01, 0.1, 0.3, 0.45):
    _, _, perda = treinar(lr, 20)
    print(f"lr={lr:<5} perda final = {perda:.6g}")

# ---------- Parte 2: regressao logistica (entropia cruzada) ----------
rng = np.random.default_rng(0)
n = 200
X = rng.normal(size=(n, 2))
verdadeiro = np.array([2.0, -1.0])
p = 1 / (1 + np.exp(-(X @ verdadeiro + 0.5)))
yb = (rng.random(n) < p).astype(float)

w = np.zeros(2)
b = 0.0
for t in range(1001):
    p_hat = 1 / (1 + np.exp(-(X @ w + b)))
    perda = -np.mean(yb * np.log(p_hat) + (1 - yb) * np.log(1 - p_hat))
    if t % 250 == 0:
        print(f"passo {t:4d}: perda (entropia cruzada) = {perda:.4f}")
    g = p_hat - yb                      # dL/dz, por exemplo
    w -= 0.5 * (X.T @ g) / n
    b -= 0.5 * g.mean()
print("w estimado:", np.round(w, 2), "b:", round(b, 2), "(verdadeiro: [2, -1] e 0.5)")
