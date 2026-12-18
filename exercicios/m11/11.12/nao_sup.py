import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

# k-means à mão: 6 pontos em 2D, k=2
P = np.array([[2.0, 1.0], [3.0, 1.5], [2.5, 2.0], [8.0, 7.0], [9.0, 8.0], [8.5, 7.5]])
C = np.array([[2.0, 1.0], [3.0, 1.5]])               # centróides iniciais (ruins, de propósito)
for it in range(1, 4):
    d = np.linalg.norm(P[:, None, :] - C[None, :, :], axis=2)
    lab = d.argmin(axis=1)
    C = np.array([P[lab == k].mean(axis=0) for k in range(2)])
    inercia = sum(((P[lab == k] - C[k])**2).sum() for k in range(2))
    print(f"iter {it}: rótulos={lab} centróides={np.round(C, 3).tolist()} inércia={inercia:.3f}")

# PCA à mão: 2 variáveis, 5 observações
X = np.array([[2.0, 1.0], [3.0, 3.0], [4.0, 3.0], [5.0, 5.0], [6.0, 8.0]])
Xc = X - X.mean(axis=0)
S = Xc.T @ Xc / (len(X) - 1)
print("\ncovariância S =\n", S)
val, vec = np.linalg.eigh(S)
val, vec = val[::-1], vec[:, ::-1]
print("autovalores:", np.round(val, 4), "| fração da variância:", np.round(val / val.sum(), 4))
print("autovetor 1:", np.round(vec[:, 0], 4))
print("escore da obs. 1 no PC1:", np.round(Xc[0] @ vec[:, 0], 4))
pca = PCA().fit(X)
print("sklearn variância explicada:", np.round(pca.explained_variance_ratio_, 4), "| componentes:", np.round(pca.components_[0], 4))

# Curva de juros sintética no formato Nelson-Siegel (nível, inclinação, curvatura), 8 vencimentos
rng = np.random.default_rng(2)
T = 500
venc = np.array([0.25, 0.5, 1, 2, 3, 5, 7, 10])
lam = 0.6
inc = (1 - np.exp(-lam * venc)) / (lam * venc)          # carga da inclinação
cur = inc - np.exp(-lam * venc)                          # carga da curvatura
dn, di, dc = rng.normal(0, 0.10, T), rng.normal(0, 0.07, T), rng.normal(0, 0.07, T)
dY = (dn[:, None] + di[:, None] * inc + dc[:, None] * cur + rng.normal(0, 0.01, (T, 8)))  # variações diárias
pca = PCA().fit(dY)
print("\nvariância explicada por PC:", np.round(pca.explained_variance_ratio_[:4], 3))
print("acumulada 3 PCs:", pca.explained_variance_ratio_[:3].sum().round(3))
for i in range(3):
    print(f"PC{i+1} (cargas por vencimento):", np.round(pca.components_[i], 2))

# Clientes de banco: k-means com padronização, escolha de k por silhouette
n = 1500
g = rng.integers(0, 3, n)
centros = np.array([[3, 0.2, 2], [8, 0.4, 10], [20, 0.1, 25]])        # renda mil, uso do limite, nº de compras
Xc2 = centros[g] + rng.normal(0, [1.5, 0.08, 3], (n, 3))
Z = StandardScaler().fit_transform(Xc2)
for k in range(2, 7):
    km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(Z)
    print(f"k={k}: inércia={km.inertia_:8.1f} silhouette={silhouette_score(Z, km.labels_):.3f}")
