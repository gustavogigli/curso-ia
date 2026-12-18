import numpy as np

# 4 observações: x = anos de estudo, y = salário em R$ mil
x = np.array([10.0, 12.0, 14.0, 16.0])
y = np.array([3.0, 4.0, 4.0, 6.0])
X = np.column_stack([np.ones(4), x])      # primeira coluna de 1s = intercepto

XtX = X.T @ X
Xty = X.T @ y
print("X'X =\n", XtX)
print("X'y =", Xty)
beta = np.linalg.solve(XtX, Xty)          # resolve (X'X) beta = X'y
print("beta =", beta)
print("beta pela inversa =", np.linalg.inv(XtX) @ Xty)

# Gradiente descendente em dados padronizados
xs = (x - x.mean()) / x.std()
ys = y - y.mean()
w, lr = 0.0, 0.3
for it in range(1, 4):
    erro = w * xs - ys
    grad = 2 * np.mean(erro * xs)
    w = w - lr * grad
    print(f"iter {it}: grad = {grad:.4f}, w = {w:.4f}, perda = {np.mean((w*xs-ys)**2):.4f}")
print("w ótimo (solução fechada):", np.sum(xs*ys)/np.sum(xs*xs))

# Gradiente descendente completo, 3 parâmetros, dados simulados
rng = np.random.default_rng(0)
n = 500
Z = np.column_stack([np.ones(n), rng.normal(size=n), rng.normal(size=n)])
b_ver = np.array([1.0, 2.0, -1.0])
yy = Z @ b_ver + rng.normal(0, 0.5, n)
b = np.zeros(3)
for it in range(201):
    grad = (2 / n) * Z.T @ (Z @ b - yy)
    b = b - 0.1 * grad
    if it in (0, 1, 2, 10, 50, 200):
        print(it, np.round(b, 4), round(np.mean((Z@b-yy)**2), 4))
print("fechada:", np.round(np.linalg.solve(Z.T@Z, Z.T@yy), 4))
b = np.zeros(3)
for it in range(6):
    b = b - 1.2 * (2 / n) * Z.T @ (Z @ b - yy)   # passo grande demais
    print("lr=1.2 iter", it, np.round(b, 2))
