# Capítulo 10.8: arquivos, JSON e CSV. Rode com: python arquivos.py
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

aqui = Path(__file__).resolve().parent
dados = aqui.parent / "dados"
saida = aqui / "saida"
saida.mkdir(exist_ok=True)

# 1) Ler JSON do Banco Central (os valores vêm como TEXTO)
pontos = json.loads((dados / "ipca_433_amostra.json").read_text(encoding="utf-8"))
print(len(pontos), "pontos; primeiro:", pontos[0])

# 2) Escrever CSV no padrão brasileiro do Excel: ponto e vírgula, vírgula decimal, utf-8-sig
caminho_csv = saida / "ipca.csv"
with open(caminho_csv, "w", newline="", encoding="utf-8-sig") as f:
    escritor = csv.writer(f, delimiter=";")
    escritor.writerow(["data", "ipca_mensal_pct"])
    for p in pontos:
        escritor.writerow([p["data"], p["valor"].replace(".", ",")])
print(caminho_csv.read_text(encoding="utf-8-sig").splitlines()[:3])

# 3) Ler o CSV de volta com DictReader
with open(caminho_csv, newline="", encoding="utf-8-sig") as f:
    linhas = list(csv.DictReader(f, delimiter=";"))
valores = [float(l["ipca_mensal_pct"].replace(",", ".")) for l in linhas]
print(len(linhas), "linhas; soma simples:", round(sum(valores), 2))

# 4) Escrever JSON legível (ensure_ascii=False mantém os acentos)
resumo = {"serie": 433, "pontos": len(pontos), "origem": "amostra didática", "unidade": "% ao mês"}
(saida / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2), encoding="utf-8")
print((saida / "resumo.json").read_text(encoding="utf-8"))

# 5) JSON Lines: um objeto por linha, ideal para logs (capítulo 9.3)
registro = saida / "chamadas.jsonl"
registro.write_text("", encoding="utf-8")
for modelo, entrada, saida_tokens in [("claude-haiku-5-5", 2000, 300), ("claude-haiku-5-5", 1500, 250)]:
    evento = {
        "quando": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "modelo": modelo,
        "custo_usd": round((entrada * 0.10 + saida_tokens * 0.50) / 1_000_000, 6),
    }
    with open(registro, "a", encoding="utf-8") as f:
        f.write(json.dumps(evento, ensure_ascii=False) + "\n")
total = sum(json.loads(l)["custo_usd"] for l in registro.read_text(encoding="utf-8").splitlines())
print("custo total registrado: US$", round(total, 6))

# 6) pathlib: montar caminhos sem se preocupar com \ ou /
print(saida.name, saida.parent.name, caminho_csv.suffix, caminho_csv.stem)
print(sorted(p.name for p in saida.glob("*.json*")))
print(caminho_csv.exists(), (saida / "nao_existe.txt").exists())

# 7) Arquivo que não existe: o erro e o tratamento
try:
    open(saida / "nao_existe.txt", encoding="utf-8")
except FileNotFoundError as erro:
    print("FileNotFoundError:", Path(erro.filename).name)
