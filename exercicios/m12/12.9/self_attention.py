import math

import torch
import torch.nn.functional as F

torch.set_printoptions(precision=4, sci_mode=False)

# ---------- Parte 1: o exemplo do capitulo, com Q, K, V ja prontos ----------
Q = torch.tensor([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
K = torch.tensor([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
V = torch.tensor([[2.0, 0.0], [0.0, 4.0], [2.0, 2.0]])
d = Q.shape[-1]

pontos = Q @ K.T
print("Q K^T =\n", pontos)
escalado = pontos / math.sqrt(d)
print("Q K^T / sqrt(d) =\n", escalado)
pesos = F.softmax(escalado, dim=-1)
print("pesos (softmax por linha) =\n", pesos)
print("soma de cada linha:", pesos.sum(dim=-1).tolist())
print("saida = pesos @ V =\n", pesos @ V)

# ---------- Parte 2: com mascara causal ----------
mascara = torch.tril(torch.ones(3, 3))
mascarado = escalado.masked_fill(mascara == 0, float("-inf"))
pesos_c = F.softmax(mascarado, dim=-1)
print("\npesos causais =\n", pesos_c)
print("saida causal =\n", pesos_c @ V)

# ---------- Parte 3: de onde vem Q, K, V (projecoes aprendidas) ----------
torch.manual_seed(0)
X = torch.randn(3, 4)                       # 3 tokens, d_modelo = 4
Wq, Wk, Wv = (torch.randn(4, 2) for _ in range(3))
q, k, v = X @ Wq, X @ Wk, X @ Wv
print("\nformas: X", tuple(X.shape), "| Q", tuple(q.shape), "| K", tuple(k.shape), "| V", tuple(v.shape))
saida = F.softmax(q @ k.T / math.sqrt(2), dim=-1) @ v
print("forma da saida:", tuple(saida.shape))

# ---------- Parte 4: por que dividir por raiz de d ----------
torch.manual_seed(1)
for d in (4, 64, 512):
    q = torch.randn(10000, d)
    k = torch.randn(10000, d)
    produto = (q * k).sum(dim=1)
    print(f"d={d:4d} | desvio padrao de q.k = {produto.std():6.2f} "
          f"| depois de /sqrt(d) = {(produto / math.sqrt(d)).std():.2f}")

x = torch.randn(1, 8) * 8      # 8 pontuacoes com desvio padrao ~ 8 (d = 64 sem escala)
print("maior peso sem escala:", F.softmax(x, dim=-1).max().item())
print("maior peso com escala:", F.softmax(x / 8, dim=-1).max().item())

# ---------- Parte 5: varias cabecas ----------
B, T, C, h = 2, 5, 8, 4                     # lote, tokens, d_modelo, cabecas
x = torch.randn(B, T, C)
q = x.view(B, T, h, C // h).transpose(1, 2)
print("\nformato por cabeca (B, h, T, C/h):", tuple(q.shape))
