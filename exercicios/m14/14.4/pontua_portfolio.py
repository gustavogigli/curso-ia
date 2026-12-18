# Soma as notas (0 a 2) de cada criterio e mostra o ranking dos projetos.
# Os 6 primeiros sao candidatos a "repositorios fixados" no perfil do GitHub.
import csv
import sys

arquivo = sys.argv[1] if len(sys.argv) > 1 else "portfolio_notas.csv"

with open(arquivo, encoding="utf-8", newline="") as f:
    linhas = list(csv.DictReader(f))

criterios = [c for c in linhas[0].keys() if c != "projeto"]
maximo = 2 * len(criterios)

resultado = []
for linha in linhas:
    total = sum(int(linha[c]) for c in criterios)
    resultado.append((total, linha["projeto"]))

resultado.sort(key=lambda par: (-par[0], par[1]))

for posicao, (total, nome) in enumerate(resultado, start=1):
    fixar = "FIXAR" if posicao <= 6 else "-----"
    print(f"{posicao}. {nome:<30} {total:>2}/{maximo}  {fixar}")
