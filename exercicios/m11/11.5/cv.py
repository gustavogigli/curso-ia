import numpy as np
import pandas as pd
from sklearn.model_selection import KFold, TimeSeriesSplit, cross_val_score, GridSearchCV
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# KFold com 10 observações: quem entra em cada dobra
idx = np.arange(10)
for k, (tr, va) in enumerate(KFold(5).split(idx), 1):
    print(f"dobra {k}: treino={tr} validação={va}")
print()
for k, (tr, va) in enumerate(TimeSeriesSplit(n_splits=4).split(idx), 1):
    print(f"série {k}: treino={tr} validação={va}")

# Inflação mensal sintética (AR(2) + choque de regime) com defasagens como features
rng = np.random.default_rng(3)
T = 360
pi = np.zeros(T)
for t in range(2, T):
    regime = 0.35 if t < 200 else 0.1
    pi[t] = 0.3 + 0.6 * pi[t-1] - 0.2 * pi[t-2] + regime * rng.normal() * 2
df = pd.DataFrame({"pi": pi})
for L in range(1, 7):
    df[f"lag{L}"] = df["pi"].shift(L)
df["alvo"] = df["pi"].shift(-1)       # prever o mês seguinte
df = df.dropna().reset_index(drop=True)
X, y = df[[f"lag{L}" for L in range(1, 7)] + ["pi"]].values, df["alvo"].values

modelo = RandomForestRegressor(n_estimators=100, min_samples_leaf=1, random_state=0)
kf = cross_val_score(modelo, X, y, cv=KFold(5, shuffle=True, random_state=0), scoring="neg_root_mean_squared_error")
ts = cross_val_score(modelo, X, y, cv=TimeSeriesSplit(5), scoring="neg_root_mean_squared_error")
print(f"\nRMSE com KFold embaralhado : {-kf.mean():.3f}")
print(f"RMSE com TimeSeriesSplit   : {-ts.mean():.3f}   por dobra: {np.round(-ts, 3)}")

# Escolher alpha do Ridge com validação cruzada temporal
grade = GridSearchCV(make_pipeline(StandardScaler(), Ridge()),
                     {"ridge__alpha": [0.01, 0.1, 1, 10, 100]},
                     cv=TimeSeriesSplit(5), scoring="neg_root_mean_squared_error")
grade.fit(X, y)
print("melhor alpha:", grade.best_params_, "RMSE:", round(-grade.best_score_, 3))

# Série com tendência (nível de um índice de preços): a árvore não extrapola
t = np.arange(240)
nivel = 100 + 0.5 * t + rng.normal(0, 2, 240)
Xt, yt = t.reshape(-1, 1), nivel
rf = RandomForestRegressor(n_estimators=100, random_state=0)
kf = cross_val_score(rf, Xt, yt, cv=KFold(5, shuffle=True, random_state=0), scoring="neg_root_mean_squared_error")
ts = cross_val_score(rf, Xt, yt, cv=TimeSeriesSplit(5), scoring="neg_root_mean_squared_error")
print(f"\nTendência, RMSE KFold embaralhado: {-kf.mean():.2f} | TimeSeriesSplit: {-ts.mean():.2f}")
