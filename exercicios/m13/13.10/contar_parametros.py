"""13.10: confere os numeros do artigo "Attention Is All You Need" (modelo base) com uma conta de parametros.
Hiperparametros do modelo base (Tabela 3): N=6 camadas, d_model=512, d_ff=2048, h=8, vocabulario ~37.000
(BPE compartilhado). Rode: python contar_parametros.py"""
import math

import torch

D, DFF, H, N, V = 512, 2048, 8, 6, 37000


def atencao():
    return 4 * (D * D + D)           # W_Q, W_K, W_V, W_O, cada uma D x D (mais vies)


def ffn():
    return D * DFF + DFF + DFF * D + D


def layernorm():
    return 2 * D


encoder = N * (atencao() + ffn() + 2 * layernorm())
decoder = N * (2 * atencao() + ffn() + 3 * layernorm())   # atencao mascarada + atencao ao encoder
embeddings = V * D                                         # compartilhada entre encoder, decoder e saida
total = encoder + decoder + embeddings
print(f"encoder  : {encoder:,}")
print(f"decoder  : {decoder:,}")
print(f"embedding: {embeddings:,}")
print(f"total    : {total:,}  (o artigo diz ~65 milhoes para o modelo base)")


def posicional(T, d):
    """PE(pos,2i)=sen(pos/10000^(2i/d)); PE(pos,2i+1)=cos(pos/10000^(2i/d))"""
    pe = torch.zeros(T, d)
    pos = torch.arange(T).unsqueeze(1).float()
    i = torch.arange(0, d, 2).float()
    div = torch.pow(10000.0, i / d)
    pe[:, 0::2] = torch.sin(pos / div)
    pe[:, 1::2] = torch.cos(pos / div)
    return pe


pe = posicional(50, D)
print("\nPE[1, :4] =", [round(v, 4) for v in pe[1, :4].tolist()])
print("conferindo: sen(1) =", round(math.sin(1), 4), "| cos(1) =", round(math.cos(1), 4),
      "| sen(1/10000^(2/512)) =", round(math.sin(1 / 10000 ** (2 / 512)), 4))
# PE(pos+k) e uma funcao linear de PE(pos): o produto interno depende so da distancia
d1 = (pe[10] @ pe[13]).item()
d2 = (pe[30] @ pe[33]).item()
print(f"produto interno PE[10].PE[13] = {d1:.3f} | PE[30].PE[33] = {d2:.3f} (mesma distancia 3)")

# Taxa de aprendizado do artigo (secao 5.3): lrate = d_model^-0.5 * min(passo^-0.5, passo * warmup^-1.5)
def taxa(passo, d_model=512, warmup=4000):
    return d_model ** -0.5 * min(passo ** -0.5, passo * warmup ** -1.5)


print("\ntaxa de aprendizado do artigo (warmup = 4000):")
for passo in (1000, 4000, 16000, 100000):
    print(f"  passo {passo:6d}: {taxa(passo):.6f}")

# Tabela 1 do artigo: custo por camada. n = comprimento da sequencia, d = dimensao
n, d = 100, 512
print(f"\nn={n}, d={d}: auto-atencao n^2*d = {n * n * d:,} | recorrente n*d^2 = {n * d * d:,}")
n = 5000
print(f"n={n}, d={d}: auto-atencao n^2*d = {n * n * d:,} | recorrente n*d^2 = {n * d * d:,}")
