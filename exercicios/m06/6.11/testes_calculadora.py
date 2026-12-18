"""6.11: testes da calculadora. Rode com:  python testes_calculadora.py   (não usa a API)."""
from calculadora_custo import custo_chamada, custo_em_lote_de_chamadas


def quase(a, b):
    return abs(a - b) < 1e-9


# 2.000 tokens de entrada e 500 de saída no Haiku: (2000*0,10 + 500*0,50)/1e6 = 0,00045
assert quase(custo_chamada("haiku", 2000, 500), 0.00045)
# O mesmo no Sonnet: (2000*2 + 500*10)/1e6 = 0,009
assert quase(custo_chamada("sonnet", 2000, 500), 0.009)
# Lote: metade
assert quase(custo_chamada("haiku", 2000, 500, lote=True), 0.000225)
# Acima de 100 mil tokens o Haiku cobra 5x: (150000*0,50 + 1000*2,50)/1e6 = 0,0775
assert quase(custo_chamada("haiku", 150_000, 1000), 0.0775)
# Cache: 40.000 tokens, 3 chamadas, saída 200.
# 1a: 40000*0,125 + 200*0,50 = 5100; 2a e 3a: 40000*0,01 + 200*0,50 = 500 cada -> 6100/1e6
assert quase(custo_em_lote_de_chamadas("haiku", 40_000, 200, 3, usa_cache=True), 0.0061)
print("todos os testes passaram")
