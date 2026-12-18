# Capítulo 10.4: listas, dicionários, tuplas e conjuntos. Rode com: python colecoes.py
import json
from pathlib import Path

pasta = Path(__file__).resolve().parent.parent / "dados"
pontos = json.loads((pasta / "ipca_433_amostra.json").read_text(encoding="utf-8"))

print(type(pontos), len(pontos))
print(pontos[0])
print(pontos[-1]["data"], pontos[-1]["valor"])

# Lista: valores como float
valores = [float(p["valor"]) for p in pontos]
print(valores[:4], "...", valores[-3:])
print("max:", max(valores), "min:", min(valores), "média:", round(sum(valores) / len(valores), 3))

# Acumulado: (1+v1/100)*(1+v2/100)*... - 1
acumulado = 1.0
for v in valores[-12:]:
    acumulado *= 1 + v / 100
print("IPCA 12 meses:", round((acumulado - 1) * 100, 2))

# Dicionário: data -> valor
por_data = {p["data"]: float(p["valor"]) for p in pontos}
print(por_data["01/02/2025"], por_data.get("01/12/2030"), por_data.get("01/12/2030", "sem dado"))

# Os 3 meses de maior inflação (lista de tuplas ordenada)
ranking = sorted(por_data.items(), key=lambda par: par[1], reverse=True)[:3]
print(ranking)

# Tupla: par imutável; desempacotar
data, valor = ranking[0]
print(data, valor)

# Conjunto: sem repetição, bom para comparar
carteira_a = {"PETR4", "VALE3", "ITUB4", "WEGE3"}
carteira_b = {"VALE3", "BBAS3", "ITUB4"}
print(sorted(carteira_a & carteira_b), sorted(carteira_a | carteira_b), sorted(carteira_a - carteira_b))

# Cópia: cuidado com a referência
original = [1, 2, 3]
copia = original.copy()
copia.append(4)
print(original, copia)

# zip e enumerate
for i, (t, p) in enumerate(zip(["PETR4", "VALE3"], [38.42, 62.10]), start=1):
    print(i, t, p)
