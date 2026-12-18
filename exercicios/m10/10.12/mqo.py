# Capítulo 10.12 (parte 2): MQO com matrizes. Rode com: python mqo.py
import numpy as np

# Parte 1: o exemplo de 4 pontos que dá para conferir à mão
x_pequeno = np.array([1.0, 2.0, 3.0, 4.0])
y_pequeno = np.array([2.0, 3.0, 5.0, 6.0])
X_pequeno = np.column_stack([np.ones(4), x_pequeno])
print("X'X =", (X_pequeno.T @ X_pequeno).tolist(), "| X'y =", (X_pequeno.T @ y_pequeno).tolist())
print("beta =", np.linalg.solve(X_pequeno.T @ X_pequeno, X_pequeno.T @ y_pequeno))

# Parte 2: dados simulados
rng = np.random.default_rng(seed=42)
n = 200

# Dados simulados: salário (log) em função de anos de estudo e experiência
estudo = rng.uniform(8, 20, size=n)
experiencia = rng.uniform(0, 30, size=n)
erro = rng.normal(0, 0.3, size=n)
y = 0.8 + 0.10 * estudo + 0.02 * experiencia + erro        # verdadeiro: b0=0.8, b1=0.10, b2=0.02

# Matriz de desenho X: uma coluna de 1s (intercepto) + os regressores
X = np.column_stack([np.ones(n), estudo, experiencia])
print("X:", X.shape, "y:", y.shape)

# 1) Fórmula do livro: beta = (X'X)^{-1} X'y
beta_inv = np.linalg.inv(X.T @ X) @ X.T @ y

# 2) Resolver o sistema normal (X'X) beta = X'y, sem inverter (mais estável)
beta_solve = np.linalg.solve(X.T @ X, X.T @ y)

# 3) Mínimos quadrados via decomposição numérica (o que o software usa)
beta_lstsq, *_ = np.linalg.lstsq(X, y, rcond=None)

np.set_printoptions(precision=4, suppress=True)
print("inv   :", beta_inv)
print("solve :", beta_solve)
print("lstsq :", beta_lstsq)
print("iguais:", np.allclose(beta_inv, beta_solve) and np.allclose(beta_solve, beta_lstsq))

# Resíduos, sigma^2, erros-padrão, R^2
resid = y - X @ beta_solve
k = X.shape[1]
sigma2 = resid @ resid / (n - k)
var_beta = sigma2 * np.linalg.inv(X.T @ X)
ep = np.sqrt(np.diag(var_beta))
r2 = 1 - (resid @ resid) / np.sum((y - y.mean()) ** 2)
print("erro-padrão:", ep)
print("estatística t:", beta_solve / ep)
print("R2:", round(float(r2), 4), "| sigma:", round(float(np.sqrt(sigma2)), 4))

# Multicolinearidade perfeita: a quarta coluna é o dobro da segunda
X_ruim = np.column_stack([X, 2 * X[:, 1]])
print("posto de X_ruim:", np.linalg.matrix_rank(X_ruim), "de", X_ruim.shape[1], "colunas")
try:
    np.linalg.inv(X_ruim.T @ X_ruim)
    print("inv não reclamou (mas o resultado seria lixo numérico)")
except np.linalg.LinAlgError as erro:
    print("LinAlgError:", erro)
beta_min, _, posto, _ = np.linalg.lstsq(X_ruim, y, rcond=None)
print("lstsq ainda responde, com posto", posto, "->", beta_min)
