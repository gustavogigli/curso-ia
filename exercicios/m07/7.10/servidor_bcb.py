"""7.10: servidor MCP com séries do Banco Central (SGS). Transporte stdio.

IMPORTANTE: num servidor stdio, o canal de saída (stdout) é o fio da conversa com o cliente.
Nunca use print() aqui. Para depurar, escreva em stderr (print(..., file=sys.stderr)).
"""
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from typing import Annotated

from mcp.server.mcpserver import MCPServer
from pydantic import Field

mcp = MCPServer(
    "bcb-series",
    instructions=(
        "Séries temporais públicas do Banco Central do Brasil (SGS). "
        "Use listar_series_comuns para descobrir códigos e buscar_serie ou ultimos_valores para os dados."
    ),
)

SERIES_COMUNS = {
    432: ("Meta da taxa Selic", "% a.a.", "diária"),
    433: ("IPCA, variação mensal", "%", "mensal"),
    1: ("Dólar comercial, venda", "R$", "diária"),
    24363: ("IBC-Br, índice de atividade econômica", "índice", "mensal"),
}

URL_SGS = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados{caminho}?{consulta}"
MAX_PONTOS = 60


def baixar_json(url: str):
    pedido = urllib.request.Request(url, headers={"User-Agent": "curso-ia-mcp/1.0"})
    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        return json.loads(resposta.read().decode("utf-8"))


def formatar(codigo: int, pontos: list) -> str:
    if not pontos:
        return "Sem dados nesse período. Confira o código e as datas."
    nome, unidade, _ = SERIES_COMUNS.get(codigo, (f"Série {codigo}", "", ""))
    cabecalho = f"{nome} (SGS {codigo}), unidade: {unidade or 'ver SGS'}; {len(pontos)} pontos."
    if len(pontos) > MAX_PONTOS:
        pontos = pontos[-MAX_PONTOS:]
        cabecalho += f" Mostrando só os últimos {MAX_PONTOS}; peça um período menor para ver tudo."
    return cabecalho + "\n" + "\n".join(f"{p['data']}: {p['valor']}" for p in pontos)


@mcp.tool()
def listar_series_comuns() -> str:
    """Lista as séries do SGS mais usadas, com código, unidade e periodicidade."""
    linhas = [f"{c}: {n} ({u}, {p})" for c, (n, u, p) in SERIES_COMUNS.items()]
    return "\n".join(linhas)


@mcp.tool()
def buscar_serie(
    codigo: Annotated[int, Field(description="Código da série no SGS, por exemplo 432 (meta da Selic).")],
    data_inicial: Annotated[str, Field(description="Data inicial no formato dd/mm/aaaa.")],
    data_final: Annotated[str, Field(description="Data final no formato dd/mm/aaaa. Séries diárias aceitam no máximo 10 anos.")],
) -> str:
    """Busca uma série do SGS (Banco Central do Brasil) por código e período. Devolve data e valor de cada ponto."""
    try:
        for texto in (data_inicial, data_final):
            datetime.strptime(texto, "%d/%m/%Y")
        consulta = urllib.parse.urlencode(
            {"formato": "json", "dataInicial": data_inicial, "dataFinal": data_final}
        )
        url = URL_SGS.format(codigo=codigo, caminho="", consulta=consulta)
        return formatar(codigo, baixar_json(url))
    except ValueError:
        return "Erro: use datas no formato dd/mm/aaaa, por exemplo 31/01/2025."
    except urllib.error.HTTPError as erro:
        return f"Erro: o Banco Central respondeu HTTP {erro.code}. Reduza o período ou confira o código."
    except urllib.error.URLError as erro:
        return f"Erro: falha de conexão ({erro.reason})."


@mcp.tool()
def ultimos_valores(
    codigo: Annotated[int, Field(description="Código da série no SGS, por exemplo 433 (IPCA mensal).")],
    quantidade: Annotated[int, Field(description="Quantos valores trazer, de 1 a 60.")] = 12,
) -> str:
    """Devolve os N valores mais recentes de uma série do SGS (Banco Central do Brasil)."""
    quantidade = max(1, min(int(quantidade), MAX_PONTOS))
    try:
        url = URL_SGS.format(codigo=codigo, caminho=f"/ultimos/{quantidade}", consulta="formato=json")
        return formatar(codigo, baixar_json(url))
    except urllib.error.HTTPError as erro:
        return f"Erro: o Banco Central respondeu HTTP {erro.code}. Confira o código."
    except urllib.error.URLError as erro:
        return f"Erro: falha de conexão ({erro.reason})."


@mcp.prompt()
def analisar_serie(codigo: int) -> str:
    """Modelo de pedido para analisar uma série."""
    return (
        f"Busque os últimos 24 valores da série {codigo} do SGS, descreva a tendência "
        "em três frases e diga qual é a unidade."
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")
