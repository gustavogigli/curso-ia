# Conta quais habilidades aparecem mais nas vagas e quanto voce ja cobre.
# Os dados de exemplo sao ficticios: troque por vagas reais que voce coletou.
import csv
import sys
from collections import Counter

arquivo_vagas = sys.argv[1] if len(sys.argv) > 1 else "vagas_exemplo.csv"
arquivo_minhas = sys.argv[2] if len(sys.argv) > 2 else "minhas_habilidades.txt"

with open(arquivo_minhas, encoding="utf-8") as f:
    minhas = {linha.strip().lower() for linha in f if linha.strip()}

with open(arquivo_vagas, encoding="utf-8", newline="") as f:
    vagas = list(csv.DictReader(f))

contagem = Counter()
for vaga in vagas:
    for habilidade in vaga["habilidades"].split(";"):
        contagem[habilidade.strip().lower()] += 1

print(f"{len(vagas)} vagas analisadas")
print("habilidade (vagas que pedem) -> voce tem?")
for habilidade, n in contagem.most_common():
    tem = "sim" if habilidade in minhas else "NAO"
    print(f"  {habilidade:<18} {n}/{len(vagas)}  {tem}")

for vaga in vagas:
    pedidas = {h.strip().lower() for h in vaga["habilidades"].split(";")}
    cobertas = pedidas & minhas
    print(f"{vaga['vaga']}: cobertura {len(cobertas)}/{len(pedidas)} = {len(cobertas) / len(pedidas):.0%}")
