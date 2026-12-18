import numpy as np
import statsmodels.api as sm
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from sklearn.preprocessing import PolynomialFeatures

rng = np.random.default_rng(42)
n = 120
educ = rng.uniform(8, 20, n)                      # anos de estudo
exper = rng.uniform(0, 30, n)                     # anos de experiência
ruido = rng.normal(0, 0.45, n)
lsal = 0.8 + 0.09 * educ + 0.04 * exper - 0.0007 * exper**2 + ruido  # log do salário
X = np.column_stack([educ, exper])

# 1) Econometria: inferência sobre o coeficiente da educação
X_ols = sm.add_constant(X)
ols = sm.OLS(lsal, X_ols).fit()
print("Coef. educ:", round(ols.params[1], 4), "EP:", round(ols.bse[1], 4))
print("IC 95% educ:", np.round(ols.conf_int()[1], 4))

# 2) ML: previsão fora da amostra
X_tr, X_te, y_tr, y_te = train_test_split(X, lsal, test_size=0.3, random_state=0)
for grau in [1, 2, 10]:
    poli = PolynomialFeatures(grau, include_bias=False)
    A_tr = poli.fit_transform(X_tr)
    A_te = poli.transform(X_te)
    m = LinearRegression().fit(A_tr, y_tr)
    eqm_tr = mean_squared_error(y_tr, m.predict(A_tr))
    eqm_te = mean_squared_error(y_te, m.predict(A_te))
    print(f"grau {grau:2d}: EQM treino = {eqm_tr:.4f} | EQM teste = {eqm_te:.4f}")
