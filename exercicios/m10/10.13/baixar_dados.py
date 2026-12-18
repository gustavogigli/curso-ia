"""Capítulo 10.13: baixa Selic (432), IPCA (433) e o IPCA do IBGE e salva em dados_reais/.

Rode com: python baixar_dados.py   (precisa de internet; não precisa de chave)
"""
import json
import urllib.request
from pathlib import Path

URL_SGS = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados?formato=json&dataInicial={inicio}&dataFinal={fim}"
URL_IBGE = "https://servicodados.ibge.gov.br/api/v3/agregados/1737/periodos/{periodos}/variaveis/63?localidades=N1[all]"


def baixar_json(url: str):
    pedido = urllib.request.Request(url, headers={"User-Agent": "curso-ia/1.0"})
    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        return json.loads(resposta.read().decode("utf-8"))


def salvar(pasta: Path, nome: str, dados) -> None:
    caminho = pasta / nome
    caminho.write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")
    print("salvo:", caminho.name)


if __name__ == "__main__":
    from datetime import date

    pasta = Path(__file__).resolve().parent / "dados_reais"
    pasta.mkdir(exist_ok=True)
    hoje = date.today().strftime("%d/%m/%Y")

    selic = baixar_json(URL_SGS.format(codigo=432, inicio="01/01/2024", fim=hoje))
    salvar(pasta, "selic_432.json", selic)
    print(len(selic), "pontos; último:", selic[-1])

    ipca = baixar_json(URL_SGS.format(codigo=433, inicio="01/01/2024", fim=hoje))
    salvar(pasta, "ipca_433.json", ipca)
    print(len(ipca), "pontos; último:", ipca[-1])

    ibge = baixar_json(URL_IBGE.format(periodos="-24"))
    salvar(pasta, "ibge_1737_63.json", ibge)
    print("IBGE:", ibge[0]["variavel"], "|", ibge[0]["unidade"])
