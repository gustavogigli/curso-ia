# Abre cada URL do fontes.csv e mostra o codigo de resposta. Sem pacotes extras.
import csv
import sys
import urllib.request
import urllib.error

arquivo = sys.argv[1] if len(sys.argv) > 1 else "fontes.csv"

with open(arquivo, encoding="utf-8", newline="") as f:
    linhas = list(csv.DictReader(f))

problemas = 0
for linha in linhas:
    pedido = urllib.request.Request(
        linha["url"], headers={"User-Agent": "curso-ia-verificador/1.0"}
    )
    try:
        with urllib.request.urlopen(pedido, timeout=20) as resposta:
            status = resposta.status
    except urllib.error.HTTPError as erro:
        status = erro.code
    except Exception as erro:
        status = type(erro).__name__
    marca = "OK " if status == 200 else "VER"
    if status != 200:
        problemas += 1
    print(f"{marca} {status} {linha['nome']}")

print(f"{len(linhas)} fontes, {problemas} para conferir")
