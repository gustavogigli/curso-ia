import numpy as np
import pandas as pd
from sklearn.model_selection import KFold, TimeSeriesSplit, cross_val_score, GridSearchCV
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# Ex. 1
idx = np.arange(8)
for k, (tr, va) in enumerate(KFold(4).split(idx), 1):
    print(f"Ex. 1 KFold(4) dobra {k}: treino={tr} validação={va}")
for k, (tr, va) in enumerate(TimeSeriesSplit(3).split(idx), 1):
    print(f"Ex. 1 TimeSeriesSplit(3) {k}: treino={tr} validação={va}")

# mesma série do capítulo
rng = np.random.default_rng(3)
T = 360
pi = np.zeros(T)
for t in range(2, T):
    regime = 0.35 if t < 200 else 0.1
    pi[t] = 0.3 + 0.6 * pi[t-1] - 0.2 * pi[t-2] + regime * rng.normal() * 2
df = pd.DataFrame({"pi": pi})
for L in range(1, 7):
    df[f"lag{L}"] = df["pi"].shift(L)
df["alvo"] = df["pi"].shift(-1)
df = df.dropna().reset_index(drop=True)
X, y = df[[f"lag{L}" for L in range(1, 7)] + ["pi"]].values, df["alvo"].values

# Ex. 2
g = GridSearchCV(RandomForestRegressor(n_estimators=100, random_state=0, n_jobs=-1),
                 {"min_samples_leaf": [1, 5, 20, 50]}, cv=TimeSeriesSplit(5),
                 scoring="neg_root_mean_squared_error").fit(X, y)
for p, s in zip(g.cv_results_["params"], g.cv_results_["mean_test_score"]):
    print("Ex. 2:", p, "RMSE", round(-s, 3))
print("Ex. 2: melhor:", g.best_params_)

# Ex. 3: regra de 1 erro padrão para o alpha do Ridge
alphas = [0.01, 0.1, 1, 10, 100, 1000, 3000]
med, ep = [], []
for a in alphas:
    s = -cross_val_score(make_pipeline(StandardScaler(), Ridge(alpha=a)), X, y, cv=TimeSeriesSplit(5),
                         scoring="neg_root_mean_squared_error")
    med.append(s.mean()); ep.append(s.std(ddof=1) / np.sqrt(len(s)))
    print(f"Ex. 3: alpha={a:7.2f} RMSE={s.mean():.4f} EP={ep[-1]:.4f}")
i = int(np.argmin(med)); lim = med[i] + ep[i]
esc = max(a for a, m in zip(alphas, med) if m <= lim)
print(f"Ex. 3: mínimo em alpha={alphas[i]}, limite 1EP={lim:.4f}, alpha escolhido pela regra = {esc}")
