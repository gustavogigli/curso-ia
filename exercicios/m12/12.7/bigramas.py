"""Modelo de linguagem de bigramas em nivel de caractere, nos romances de Machado."""
import math
from collections import Counter

import torch
import torch.nn.functional as F

from machado_dados import carregar

torch.manual_seed(1)
texto = carregar()
cont = Counter(texto)
simbolos = sorted(c for c, n in cont.items() if n >= 50)
para_id = {c: i for i, c in enumerate(simbolos)}
texto = "".join(c for c in texto if c in para_id)
V = len(simbolos)
ids = torch.tensor([para_id[c] for c in texto])
corte = int(0.9 * len(ids))
treino, valid = ids[:corte], ids[corte:]
print(f"vocabulario V = {V} | treino {len(treino):,} | valid {len(valid):,}")
print(f"perda de um chute uniforme: ln({V}) = {math.log(V):.4f}")

# ---------- 1) Por contagem ----------
N = torch.zeros(V, V)
for a, b in zip(treino[:-1].tolist(), treino[1:].tolist()):
    N[a, b] += 1
P = (N + 1) / (N + 1).sum(dim=1, keepdim=True)       # suavizacao: soma 1 em cada contagem


def perda_media(P, dados):
    p = P[dados[:-1], dados[1:]]
    return -p.log().mean().item()


print(f"[contagem] perda treino {perda_media(P, treino):.4f} | valid {perda_media(P, valid):.4f}")
for letra in "q", "a":
    i = para_id[letra]
    top = torch.topk(P[i], 4)
    print(f"  depois de '{letra}':", [(simbolos[j], round(p, 3)) for p, j in zip(top.values.tolist(), top.indices.tolist())])

# ---------- 2) Aprendendo a mesma tabela por gradiente descendente ----------
W = torch.zeros(V, V, requires_grad=True)             # logits: uma linha por caractere atual
opt = torch.optim.Adam([W], lr=0.05)
x, y = treino[:-1], treino[1:]
for passo in range(301):
    ix = torch.randint(len(x), (8192,))
    perda = F.cross_entropy(W[x[ix]], y[ix])
    opt.zero_grad()
    perda.backward()
    opt.step()
    if passo % 100 == 0:
        print(f"[gradiente] passo {passo:3d} | perda do lote {perda.item():.4f}")
with torch.no_grad():
    Pw = F.softmax(W, dim=1)
print(f"[gradiente] perda treino {perda_media(Pw, treino):.4f} | valid {perda_media(Pw, valid):.4f}")

# ---------- 3) Gerando texto ----------
g = torch.Generator().manual_seed(7)
atual = para_id["\n"]
saida = []
for _ in range(400):
    atual = torch.multinomial(P[atual], 1, generator=g).item()
    saida.append(simbolos[atual])
print("\n--- amostra do modelo de bigramas ---")
print("".join(saida))
