"""Embeddings aprendidos: um MLP de contexto (estilo Bengio et al., 2003) em caracteres."""
import time
from collections import Counter

import torch
import torch.nn as nn
import torch.nn.functional as F

from machado_dados import carregar

torch.manual_seed(3)
texto = carregar()
cont = Counter(texto)
simbolos = sorted(c for c, n in cont.items() if n >= 50)
para_id = {c: i for i, c in enumerate(simbolos)}
ids = torch.tensor([para_id[c] for c in texto if c in para_id])
corte = int(0.9 * len(ids))
treino, valid = ids[:corte], ids[corte:]
V, CONTEXTO, DIM = len(simbolos), 6, 10


def lote(dados, n):
    ix = torch.randint(len(dados) - CONTEXTO - 1, (n,))
    x = torch.stack([dados[i:i + CONTEXTO] for i in ix])
    y = dados[ix + CONTEXTO]
    return x, y


class ModeloContexto(nn.Module):
    def __init__(self):
        super().__init__()
        self.emb = nn.Embedding(V, DIM)                   # tabela V x DIM: uma linha por caractere
        self.oculta = nn.Linear(CONTEXTO * DIM, 200)
        self.saida = nn.Linear(200, V)

    def forward(self, x):                                 # x: (B, CONTEXTO) de ids
        e = self.emb(x)                                   # (B, CONTEXTO, DIM)
        h = torch.tanh(self.oculta(e.flatten(1)))         # (B, 200)
        return self.saida(h)                              # (B, V)


modelo = ModeloContexto()
print("parametros:", sum(p.numel() for p in modelo.parameters()),
      "| dos quais embeddings:", modelo.emb.weight.numel())
opt = torch.optim.Adam(modelo.parameters(), lr=3e-3)
inicio = time.time()
for passo in range(3001):
    x, y = lote(treino, 256)
    perda = F.cross_entropy(modelo(x), y)
    opt.zero_grad()
    perda.backward()
    opt.step()
    if passo % 1000 == 0:
        with torch.no_grad():
            xv, yv = lote(valid, 4096)
            pv = F.cross_entropy(modelo(xv), yv).item()
        print(f"passo {passo:4d} | perda treino {perda.item():.4f} | perda valid {pv:.4f} | {time.time()-inicio:.0f} s")
print("(referencia: bigramas tinham ~2.34 de perda; chute uniforme ln(V) =", round(torch.log(torch.tensor(float(V))).item(), 2), ")")

# ---------- o que a tabela aprendeu? vizinhos por similaridade de cosseno ----------
E = modelo.emb.weight.detach()
En = F.normalize(E, dim=1)
for c in ["a", "e", "m", "5", ","]:
    if c not in para_id:
        continue
    sim = En @ En[para_id[c]]
    top = torch.topk(sim, 5).indices.tolist()
    print(f"vizinhos de {c!r}:", [(simbolos[j], round(sim[j].item(), 2)) for j in top[1:]])

vogais = [para_id[c] for c in "aeiou"]
consoantes = [para_id[c] for c in "bcdfglmnprst"]
S = En @ En.T
print("cosseno medio vogal-vogal:      ", round(S[vogais][:, vogais].mean().item(), 3))
print("cosseno medio vogal-consoante:  ", round(S[vogais][:, consoantes].mean().item(), 3))
