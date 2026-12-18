import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

# Ex. 1: k-means à mão com centróides iniciais (2,1) e (9,8)
P = np.array([[2.0, 1.0], [3.0, 1.5], [2.5, 2.0], [8.0, 7.0], [9.0, 8.0], [8.5, 7.5]])
C = np.array([[2.0, 1.0], [9.0, 8.0]])
for it in range(1, 3):
    d = np.linalg.norm(P[:, None, :] - C[None, :, :], axis=2)
    lab = d.argmin(axis=1)
    C = np.array([P[lab == k].mean(axis=0) for k in range(2)])
    print(f"Ex. 1: iter {it}: rótulos={lab} centróides={np.round(C, 3).tolist()}")
    if it == 1: print("  distâncias iter 1:\n", np.round(d, 3))

# dados dos clientes
rng = np.random.default_rng(2)
n = 1500
g = rng.integers(0, 3, n)
centros = np.array([[3, 0.2, 2], [8, 0.4, 10], [20, 0.1, 25]])
Xc2 = centros[g] + rng.normal(0, [1.5, 0.08, 3], (n, 3))
# Ex. 2: PCA em covariância vs correlação
print("Ex. 2: variâncias das colunas:", np.round(Xc2.var(axis=0), 3))
p1 = PCA().fit(Xc2); p2 = PCA().fit(StandardScaler().fit_transform(Xc2))
print("  PCA covariância: ", np.round(p1.explained_variance_ratio_, 3), "PC1:", np.round(p1.components_[0], 3))
print("  PCA padronizado:", np.round(p2.explained_variance_ratio_, 3), "PC1:", np.round(p2.components_[0], 3))

# Ex. 3: reconstrução da curva de juros com 1, 2 e 3 PCs; k-means nos escores
T = 500
venc = np.array([0.25, 0.5, 1, 2, 3, 5, 7, 10]); lam = 0.6
inc = (1 - np.exp(-lam * venc)) / (lam * venc); cur = inc - np.exp(-lam * venc)
r2 = np.random.default_rng(2)
dn, di, dc = r2.normal(0, 0.10, T), r2.normal(0, 0.07, T), r2.normal(0, 0.07, T)
dY = dn[:, None] + di[:, None] * inc + dc[:, None] * cur + r2.normal(0, 0.01, (T, 8))
pca = PCA().fit(dY)
for k in [1, 2, 3]:
    Z = pca.transform(dY)[:, :k]
    rec = Z @ pca.components_[:k] + pca.mean_
    print(f"Ex. 3: {k} PC(s): RMSE de reconstrução = {np.sqrt(np.mean((dY - rec)**2)):.4f} (desvio dos dados originais {dY.std():.4f})")
Z3 = pca.transform(dY)[:, :3]
for k in [2, 3, 4]:
    km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(Z3)
    print(f"  k-means nos 3 escores, k={k}: silhouette={silhouette_score(Z3, km.labels_):.3f}")
