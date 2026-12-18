import numpy as np
import statsmodels.api as sm
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from sklearn.preprocessing import PolynomialFeatures

def gerar(n=120, seed=42, com_habilidade=False):
    rng = np.random.default_rng(seed)
    habil = rng.normal(0, 1, n)
    educ = np.clip(13 + 2.0 * habil + rng.normal(0, 2.5, n), 8, 20)    # habilidosos estudam mais
    exper = rng.uniform(0, 30, n)
    lsal = 0.8 + 0.06 * educ + 0.04 * exper - 0.0007 * exper**2 + 0.15 * habil + rng.normal(0, 0.4, n)
    return educ, exper, habil, lsal

# Ex. 1: variação do EQM de teste com a semente da divisão
rng = np.random.default_rng(42); n = 120
educ = rng.uniform(8, 20, n); exper = rng.uniform(0, 30, n)
lsal = 0.8 + 0.09 * educ + 0.04 * exper - 0.0007 * exper**2 + rng.normal(0, 0.45, n)
X = np.column_stack([educ, exper])
print("Ex. 1")
for rs in [1, 2, 3, 4, 5]:
    X_tr, X_te, y_tr, y_te = train_test_split(X, lsal, test_size=0.3, random_state=rs)
    m = LinearRegression().fit(X_tr, y_tr)
    print(f"  random_state={rs}: EQM teste = {mean_squared_error(y_te, m.predict(X_te)):.4f}")

# Ex. 2: R2 dentro e fora da amostra
print("Ex. 2")
X_tr, X_te, y_tr, y_te = train_test_split(X, lsal, test_size=0.3, random_state=0)
for grau in [1, 10]:
    poli = PolynomialFeatures(grau, include_bias=False)
    A_tr, A_te = poli.fit_transform(X_tr), poli.transform(X_te)
    m = LinearRegression().fit(A_tr, y_tr)
    print(f"  grau {grau:2d}: R2 treino = {m.score(A_tr, y_tr):.3f} | R2 teste = {m.score(A_te, y_te):.3f}")

# Ex. 3: variável omitida: beta enviesado, previsão quase igual
print("Ex. 3")
educ, exper, habil, lsal = gerar(n=2000)
completo = sm.OLS(lsal, sm.add_constant(np.column_stack([educ, exper, exper**2, habil]))).fit()
omitido = sm.OLS(lsal, sm.add_constant(np.column_stack([educ, exper, exper**2]))).fit()
print(f"  coef. educ com habilidade: {completo.params[1]:.4f} | sem habilidade: {omitido.params[1]:.4f} | verdadeiro: 0.06")
Xa = np.column_stack([educ, exper, exper**2, habil]); Xb = Xa[:, :3]
idx_tr, idx_te = train_test_split(np.arange(2000), test_size=0.3, random_state=0)
for nome, M in [("com habilidade", Xa), ("sem habilidade", Xb)]:
    m = LinearRegression().fit(M[idx_tr], lsal[idx_tr])
    print(f"  EQM teste {nome}: {mean_squared_error(lsal[idx_te], m.predict(M[idx_te])):.4f}")
