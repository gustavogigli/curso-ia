# Contas do capitulo 14.1: queda de preco e horizonte de agentes.
import math

fator_ano = 13          # Epoch AI, 22/9/2026: preco por nivel fixo cai 13x por ano
custo_hoje = 1.00       # US$ por tarefa hoje

for anos in (1, 2):
    custo = custo_hoje / fator_ano ** anos
    if anos == 1:
        print(f"Preco apos 1 ano (13x/ano): US$ {custo:.4f}")
    else:
        print(f"Preco apos {anos} anos: US$ {custo:.4f}")

por_trimestre = 1 - 1 / fator_ano ** 0.25
print(f"Queda por trimestre: {por_trimestre * 100:.1f}%")

doubling_meses = 3.6    # METR, 20/11/2026
horizonte_h = 27        # horas, subconjunto verificavel
fator_anual = 2 ** (12 / doubling_meses)
print(f"Fator anual do horizonte (doubling {doubling_meses} meses): {fator_anual:.1f}x")
print(f"Horizonte em 12 meses se linear em log: {horizonte_h * fator_anual:.1f} h")
meses = doubling_meses * math.log2(200 / horizonte_h)
print(f"Meses ate 200 h a partir de {horizonte_h} h: {meses:.1f}")
