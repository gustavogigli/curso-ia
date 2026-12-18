"""Testes de rendimento.py com valores calculados a mao (calculadora).

Rode com: py testar_rendimento.py
"""
from rendimento import acumular_taxas, taxa_real, selic_diaria, media_ultimos

ipca = [0.42, 0.83, 0.16, 0.38, 0.44, 0.26]

# (nome, valor obtido, valor esperado, tolerancia)
casos = [
    ("acumular_taxas (composto)", acumular_taxas(ipca), 2.5146, 0.0005),
    ("taxa_real (Fisher)", taxa_real(14.9, 4.5), 9.9522, 0.0005),
    ("selic_diaria (base 252)", selic_diaria(14.9), 0.0551, 0.0001),
    ("media_ultimos (janela maior que a lista)", media_ultimos([1, 2, 3], 5), 2.0, 0.0001),
]

falhas = 0
for nome, obtido, esperado, tol in casos:
    if abs(obtido - esperado) <= tol:
        print(f"OK     {nome}")
    else:
        falhas += 1
        print(f"FALHOU {nome}: esperado {esperado}, veio {round(obtido, 4)}")

print(f"{len(casos) - falhas} de {len(casos)} testes passaram.")
raise SystemExit(1 if falhas else 0)
