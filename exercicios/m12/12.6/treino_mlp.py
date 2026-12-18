"""Treino de ponta a ponta de uma rede pequena em PyTorch (CPU)."""
import math
import time

import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

torch.manual_seed(0)
rng = np.random.default_rng(0)


def luas(n, ruido=0.2):
    """Duas meias-luas entrelacadas: nenhuma reta separa as classes."""
    t = rng.uniform(0, math.pi, n // 2)
    a = np.c_[np.cos(t), np.sin(t)]
    b = np.c_[1 - np.cos(t), 0.5 - np.sin(t)]
    X = np.vstack([a, b]) + rng.normal(0, ruido, (n, 2))
    y = np.r_[np.zeros(n // 2), np.ones(n // 2)]
    i = rng.permutation(n)
    return torch.tensor(X[i], dtype=torch.float32), torch.tensor(y[i], dtype=torch.float32)


X, y = luas(3000)
Xtr, ytr = X[:2000], y[:2000]
Xva, yva = X[2000:2500], y[2000:2500]
Xte, yte = X[2500:], y[2500:]
carregador = DataLoader(TensorDataset(Xtr, ytr), batch_size=64, shuffle=True)


def acuracia(modelo, X, y):
    modelo.eval()
    with torch.no_grad():
        pred = (modelo(X).squeeze(1) > 0).float()   # logit > 0  <=>  probabilidade > 0.5
    return (pred == y).float().mean().item()


def treinar(modelo, epocas=60, lr=0.01):
    perda_fn = nn.BCEWithLogitsLoss()               # sigmoid + entropia cruzada, estavel
    otim = torch.optim.Adam(modelo.parameters(), lr=lr)
    for epoca in range(1, epocas + 1):
        modelo.train()
        soma = 0.0
        for xb, yb in carregador:
            logits = modelo(xb).squeeze(1)
            perda = perda_fn(logits, yb)
            otim.zero_grad()
            perda.backward()
            otim.step()
            soma += perda.item() * len(xb)
        if epoca == 1 or epoca % 15 == 0:
            modelo.eval()
            with torch.no_grad():
                pva = perda_fn(modelo(Xva).squeeze(1), yva).item()
            print(f"epoca {epoca:3d} | perda treino {soma/len(Xtr):.4f} | "
                  f"perda valid {pva:.4f} | acc valid {acuracia(modelo, Xva, yva):.3f}")
    return modelo


print("== Modelo linear (equivale a uma regressao logistica) ==")
linear = treinar(nn.Linear(2, 1))
print(f"acuracia no teste: {acuracia(linear, Xte, yte):.3f}\n")

print("== MLP 2-32-32-1 com ReLU ==")
mlp = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 32), nn.ReLU(), nn.Linear(32, 1))
print("parametros:", sum(p.numel() for p in mlp.parameters()))
inicio = time.time()
treinar(mlp)
print(f"acuracia no teste: {acuracia(mlp, Xte, yte):.3f} | tempo: {time.time()-inicio:.1f} s")

# salvar e recarregar os pesos
torch.save(mlp.state_dict(), "mlp.pt")
copia = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 32), nn.ReLU(), nn.Linear(32, 1))
copia.load_state_dict(torch.load("mlp.pt"))
print("acuracia da copia carregada:", round(acuracia(copia, Xte, yte), 3))
