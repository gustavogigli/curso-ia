"""9.6: calcula o k de k-anonimato de uma tabela pelos quase-identificadores. Sem API.
Uso: python k_anonimato.py
"""
from collections import Counter

# Tabela FICTÍCIA: (faixa de idade, CEP com 3 dígitos, sexo). O nome já foi removido.
REGISTROS = [
    ("30-39", "010", "F"), ("30-39", "010", "F"), ("30-39", "010", "F"),
    ("40-49", "010", "M"), ("40-49", "010", "M"),
    ("30-39", "013", "M"),
    ("50-59", "013", "F"), ("50-59", "013", "F"),
]

grupos = Counter(REGISTROS)
for chave, n in sorted(grupos.items()):
    print(chave, "->", n, "registro(s)")
k = min(grupos.values())
print(f"k = {k}: toda combinação aparece em pelo menos {k} registro(s)")
unicos = [c for c, n in grupos.items() if n == 1]
print(f"Combinações únicas (reidentificáveis por quem conheça os três atributos): {unicos}")
