"""13.7: a perda do DPO calculada a mao e com PyTorch. Rode: python dpo_loss.py"""
import math

import torch
import torch.nn.functional as F


def dpo_perda(lp_pol_w, lp_pol_l, lp_ref_w, lp_ref_l, beta=0.1):
    """lp_* = log-probabilidade da resposta inteira (soma dos log-probs dos tokens).
    w = resposta escolhida (winner), l = rejeitada (loser). pol = modelo sendo treinado, ref = congelado."""
    margem = beta * ((lp_pol_w - lp_ref_w) - (lp_pol_l - lp_ref_l))
    return -F.logsigmoid(margem), margem


# Exemplo numerico do capitulo
lp_pol_w, lp_pol_l = torch.tensor(-12.0), torch.tensor(-15.0)
lp_ref_w, lp_ref_l = torch.tensor(-13.0), torch.tensor(-14.0)
perda, margem = dpo_perda(lp_pol_w, lp_pol_l, lp_ref_w, lp_ref_l, beta=0.1)
print(f"margem = {margem.item():.4f}")
print(f"perda  = {perda.item():.4f}")
print(f"conferindo a mao: ln(1 + e^-0.2) = {math.log(1 + math.exp(-0.2)):.4f}")

# Se o modelo ainda e igual ao de referencia, a margem e 0 e a perda e ln 2
p0, _ = dpo_perda(lp_ref_w, lp_ref_l, lp_ref_w, lp_ref_l)
print(f"modelo = referencia: perda {p0.item():.4f} (ln 2 = {math.log(2):.4f})")

# Treino de brinquedo: so 2 numeros a otimizar (log-probs da politica) e gradiente
w = torch.tensor(-13.0, requires_grad=True)
l = torch.tensor(-14.0, requires_grad=True)
opt = torch.optim.SGD([w, l], lr=1.0)
for passo in range(5):
    opt.zero_grad()
    perda, margem = dpo_perda(w, l, lp_ref_w, lp_ref_l, beta=0.1)
    perda.backward()
    opt.step()
    print(f"passo {passo}: perda {perda.item():.4f} | log p(escolhida) {w.item():.2f} | log p(rejeitada) {l.item():.2f}")
