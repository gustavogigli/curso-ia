"""Cliente falso da Messages API para testar o agente de pesquisa sem chave e sem custo.

Ele devolve respostas roteirizadas com a mesma forma das reais (blocos, stop_reason, usage com server_tool_use).
Os dados são FICTÍCIOS (empresa Modelo S.A., MODL3).
"""
from types import SimpleNamespace as NS

URL_RI = "https://ri.empresa-modelo.example/resultados-3t26"


def uso(entrada, saida, buscas=0):
    return NS(input_tokens=entrada, output_tokens=saida, cache_creation_input_tokens=0, cache_read_input_tokens=0,
              server_tool_use=NS(web_search_requests=buscas))


def texto(t):
    return NS(type="text", text=t)


def usar(i, nome, entrada):
    return NS(type="tool_use", id=f"toolu_{i}", name=nome, input=entrada)


def resultado_de_busca(urls):
    return NS(type="web_search_tool_result", tool_use_id="srvtoolu_1", content=[NS(url=u, title="resultado") for u in urls])


def resposta(blocos, parada, entrada, saida, buscas=0):
    return NS(content=blocos, stop_reason=parada, usage=uso(entrada, saida, buscas))


RELATORIO_BOM = """## Resumo
A Modelo S.A. (MODL3) cresceu a receita 11,83% no 3T26 e tem alavancagem de 1,22x.

## Indicadores
- Margem líquida do 3T26: 12,70% (lucro 612 / receita 4.820, R$ milhões)
- Crescimento da receita contra o 3T25: 11,83%
- Dívida líquida / EBITDA anualizado: 1,22x

## Contexto macro
A meta da Selic estava em 14,50% ao ano na última leitura (série 432).

## Fontes
- https://ri.empresa-modelo.example/resultados-3t26 (release do 3T26), lido em 2026-12-18
- Banco Central, SGS série 432

## Limites
Dados fictícios de exercício. Isto não é recomendação de investimento.
"""

RELATORIO_INVENTADO = RELATORIO_BOM.replace("1,22x.\n\n## Indicadores", "1,22x e um lucro de R$ 900 milhões.\n\n## Indicadores")


def roteiro(relatorio=RELATORIO_BOM):
    """Lista de respostas, na ordem em que o agente vai pedi-las."""
    return [
        resposta([texto("Vou buscar o release."), resultado_de_busca([URL_RI])], "pause_turn", 900, 60, buscas=1),
        resposta([
            usar(1, "registrar_dado", {"nome": "receita_3T26", "valor": 4820, "unidade": "R$ milhões", "fonte": URL_RI}),
            usar(2, "registrar_dado", {"nome": "receita_3T25", "valor": 4310, "unidade": "R$ milhões", "fonte": URL_RI}),
            usar(3, "registrar_dado", {"nome": "lucro_3T26", "valor": 612, "unidade": "R$ milhões", "fonte": URL_RI}),
            usar(4, "registrar_dado", {"nome": "divida_liquida", "valor": 6100, "unidade": "R$ milhões", "fonte": URL_RI}),
            usar(5, "registrar_dado", {"nome": "ebitda_3T26", "valor": 1250, "unidade": "R$ milhões", "fonte": URL_RI}),
        ], "tool_use", 1500, 200),
        resposta([
            usar(6, "calculadora", {"expressao": "612 / 4820 * 100"}),
            usar(7, "calculadora", {"expressao": "(4820 / 4310 - 1) * 100"}),
            usar(8, "calculadora", {"expressao": "6100 / (1250 * 4)"}),
            usar(9, "serie_bcb", {"codigo": 432, "data_inicial": "10/12/2026", "data_final": "18/12/2026"}),
        ], "tool_use", 1900, 160),
        resposta([usar(10, "salvar_relatorio", {"ticker": "MODL3", "markdown": relatorio})], "tool_use", 2300, 420),
        resposta([texto("Relatório salvo.")], "end_turn", 2500, 20),
    ]


class ClienteFalso:
    def __init__(self, respostas):
        self.respostas = list(respostas)
        self.pedidos = []  # guarda os argumentos de cada chamada, para os testes conferirem
        self.messages = self

    def create(self, **kwargs):
        self.pedidos.append(kwargs)
        return self.respostas.pop(0)
