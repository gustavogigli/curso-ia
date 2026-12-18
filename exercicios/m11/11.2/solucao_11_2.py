import numpy as np

# Ex. 1: beta à mão para x=[1,2,3], y=[2,2,4]
x = np.array([1.0, 2.0, 3.0]); y = np.array([2.0, 2.0, 4.0])
X = np.column_stack([np.ones(3), x])
print("Ex. 1: X'X =", (X.T @ X).tolist(), "X'y =", (X.T @ y).tolist())
print("  beta =", np.linalg.solve(X.T @ X, X.T @ y))

# Ex. 2: iterações até |grad| < 1e-6 para vários passos (problema de 1 parâmetro: grad = 2w - 2,0125)
for lr in [0.05, 0.3, 0.5, 0.9, 1.0, 1.1]:
    w, it = 0.0, 0
    while abs(2 * w - 2.0125) > 1e-6 and it < 1000:
        w -= lr * (2 * w - 2.0125); it += 1
    print(f"Ex. 2: lr={lr:4.2f} fator |1-2lr|={abs(1-2*lr):.2f} iterações={it:4d} w={w:.4f}")

# Ex. 3: colinearidade forte
rng = np.random.default_rng(0)
n = 200
a = rng.normal(size=n)
b = a + rng.normal(0, 1e-4, n)                 # quase igual a a
y = 1 + 2 * a + 1 * b + rng.normal(0, 0.1, n)
X = np.column_stack([np.ones(n), a, b])
print("Ex. 3: número de condição de X'X:", f"{np.linalg.cond(X.T @ X):.2e}")
print("  solve :", np.round(np.linalg.solve(X.T @ X, X.T @ y), 3))
print("  lstsq :", np.round(np.linalg.lstsq(X, y, rcond=None)[0], 3))
print("  soma dos coef. de a e b (o que os dados identificam):", round(float(np.linalg.lstsq(X, y, rcond=None)[0][1:].sum()), 3))
for lr in [0.01, 0.1]:
    bb = np.zeros(3)
    for _ in range(5000):
        bb -= lr * (2 / n) * X.T @ (X @ bb - y)
    print(f"  GD lr={lr}: {np.round(bb, 3)} EQM={np.mean((X@bb-y)**2):.4f}")
