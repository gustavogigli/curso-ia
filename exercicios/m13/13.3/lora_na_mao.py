"""13.3: LoRA feito a mao em PyTorch, num modelo minusculo, em CPU.
Ideia: pre-treinar uma rede numa tarefa, congelar, e ajustar uma tarefa NOVA so com A e B.
Rode: python lora_na_mao.py"""
import torch
import torch.nn as nn

torch.manual_seed(0)


class LoRALinear(nn.Module):
    """y = x W^T + b + (alpha / r) * x A^T B^T, com W congelada."""

    def __init__(self, base: nn.Linear, r: int = 4, alpha: int = 8):
        super().__init__()
        self.base = base
        for p in self.base.parameters():
            p.requires_grad = False                      # congela W e b
        self.A = nn.Parameter(torch.randn(r, base.in_features) * 0.01)   # r x d_entrada
        self.B = nn.Parameter(torch.zeros(base.out_features, r))         # d_saida x r (zeros!)
        self.escala = alpha / r

    def forward(self, x):
        return self.base(x) + self.escala * (x @ self.A.T) @ self.B.T

    def fundir(self) -> nn.Linear:
        """Devolve uma Linear comum com W + (alpha/r) * B A (merge)."""
        nova = nn.Linear(self.base.in_features, self.base.out_features)
        with torch.no_grad():
            nova.weight.copy_(self.base.weight + self.escala * self.B @ self.A)
            nova.bias.copy_(self.base.bias)
        return nova


def treina(modelo, x, y, passos, lr):
    params = [p for p in modelo.parameters() if p.requires_grad]
    opt = torch.optim.Adam(params, lr=lr)
    for _ in range(passos):
        opt.zero_grad()
        perda = ((modelo(x) - y) ** 2).mean()
        perda.backward()
        opt.step()
    return perda.item()


def conta(modelo):
    treinaveis = sum(p.numel() for p in modelo.parameters() if p.requires_grad)
    total = sum(p.numel() for p in modelo.parameters())
    return treinaveis, total


# tarefa 1 (pre-treino): y = seno da soma ponderada; tarefa 2 (ajuste): a mesma coisa com uma pequena mudanca
x = torch.randn(512, 16)
w1 = torch.randn(16, 1)
y1 = torch.sin(x @ w1)
y2 = torch.sin(x @ w1) + 0.5 * x[:, :1]       # "novo comportamento": soma 0.5 * primeira coluna

modelo = nn.Sequential(nn.Linear(16, 64), nn.Tanh(), nn.Linear(64, 64), nn.Tanh(), nn.Linear(64, 1))
perda_pre = treina(modelo, x, y1, 600, 1e-2)
print(f"pre-treino: perda na tarefa 1 = {perda_pre:.4f}")
print(f"antes do ajuste: perda na tarefa 2 = {((modelo(x) - y2) ** 2).mean().item():.4f}")

pesos_antes = modelo[2].weight.detach().clone()

# troca a camada do meio por LoRA (a camada 64x64 tem 4160 parametros)
modelo[2] = LoRALinear(modelo[2], r=4, alpha=8)
for p in list(modelo[0].parameters()) + list(modelo[4].parameters()):
    p.requires_grad = False                                   # congela o resto
t, total = conta(modelo)
print(f"treinaveis: {t} de {total} ({t / total:.1%})")

perda_ft = treina(modelo, x, y2, 800, 1e-2)
print(f"depois do ajuste LoRA: perda na tarefa 2 = {perda_ft:.4f}")

assert torch.equal(modelo[2].base.weight, pesos_antes), "W mudou! nao deveria"
print("W original ficou intacta: OK")

# merge: a camada fundida deve dar a mesma saida
saida_lora = modelo(x)
modelo[2] = modelo[2].fundir()
saida_fundida = modelo(x)
print("merge identico ao LoRA:", torch.allclose(saida_lora, saida_fundida, atol=1e-5))
