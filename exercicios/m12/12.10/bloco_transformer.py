import torch
import torch.nn as nn
import torch.nn.functional as F


class Bloco(nn.Module):
    """Um bloco de transformer (decoder), versao pre-LayerNorm."""

    def __init__(self, d, n_head):
        super().__init__()
        self.n_head = n_head
        self.ln1 = nn.LayerNorm(d)
        self.qkv = nn.Linear(d, 3 * d)
        self.proj = nn.Linear(d, d)
        self.ln2 = nn.LayerNorm(d)
        self.fc1 = nn.Linear(d, 4 * d)
        self.fc2 = nn.Linear(4 * d, d)

    def forward(self, x):
        B, T, C = x.shape
        q, k, v = self.qkv(self.ln1(x)).split(C, dim=2)
        q, k, v = (t.view(B, T, self.n_head, -1).transpose(1, 2) for t in (q, k, v))
        y = F.scaled_dot_product_attention(q, k, v, is_causal=True)   # softmax(QK^T/sqrt(d)+mascara)V
        x = x + self.proj(y.transpose(1, 2).reshape(B, T, C))         # residual 1
        x = x + self.fc2(F.gelu(self.fc1(self.ln2(x))))               # residual 2
        return x


torch.manual_seed(0)
d, h = 64, 4
bloco = Bloco(d, h)
x = torch.randn(2, 10, d)
y = bloco(x)
print("entrada:", tuple(x.shape), "-> saida:", tuple(y.shape), "(mesma forma, por isso da para empilhar)")

# Teste de causalidade: mudar o ultimo token nao pode alterar as saidas anteriores
x2 = x.clone()
x2[:, -1, :] += 5.0
y2 = bloco(x2)
print("posicoes 0..8 iguais apos mudar o token 9?", torch.allclose(y[:, :-1], y2[:, :-1], atol=1e-6))
print("posicao 9 mudou?", not torch.allclose(y[:, -1], y2[:, -1]))


# Contagem de parametros
def formula_bloco(d):
    return 12 * d * d + 13 * d


real = sum(p.numel() for p in bloco.parameters())
print(f"\nbloco com d={d}: real = {real:,} | formula 12d^2 + 13d = {formula_bloco(d):,}")


def gpt_total(vocab, contexto, d, camadas):
    # embedding de tokens + de posicoes + blocos + LayerNorm final (cabeca compartilhada com o embedding)
    return vocab * d + contexto * d + camadas * formula_bloco(d) + 2 * d


for nome, vocab, ctx, dm, L in [("mini-GPT do curso", 89, 128, 128, 4),
                                ("GPT-2 small", 50257, 1024, 768, 12),
                                ("GPT-2 medium", 50257, 1024, 1024, 24)]:
    print(f"{nome:18s}: {gpt_total(vocab, ctx, dm, L):>13,} parametros")
