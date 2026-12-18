"""7.6: as mesmas capacidades com ferramentas mal desenhadas e bem desenhadas. Mede a diferença.

Base de dados: três empresas FICTÍCIAS. Seis perguntas, cada uma repetida 2 vezes, em dois conjuntos.
Custo estimado (Haiku 5.5): 6 perguntas x 2 repetições x 2 conjuntos = 24 execuções de ~3 chamadas,
~1.000 tokens de entrada e ~250 de saída por chamada: (1.000 x 0,10 + 250 x 0,50) / 1.000.000 = US$ 0,000225.
24 x 3 x 0,000225 = ~US$ 0,016 (o conjunto ruim tende a gastar mais passos e tokens).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.3"))
import agente  # noqa: E402

REPETICOES = 2

BASE = {  # valores em R$ milhões
    "MODL3": {"receita_liquida": {"3T25": 4310, "3T26": 4820}, "lucro_liquido": {"3T25": 540, "3T26": 612},
              "divida_liquida": {"3T25": 5800, "3T26": 6100}, "ebitda": {"3T25": 1180, "3T26": 1250}},
    "EXEM4": {"receita_liquida": {"3T25": 2100, "3T26": 2310}, "lucro_liquido": {"3T25": 150, "3T26": 129},
              "divida_liquida": {"3T25": 3200, "3T26": 3500}, "ebitda": {"3T25": 420, "3T26": 400}},
    "TESTE3": {"receita_liquida": {"3T25": 980, "3T26": 1250}, "lucro_liquido": {"3T25": 60, "3T26": 110},
               "divida_liquida": {"3T25": 400, "3T26": 350}, "ebitda": {"3T25": 170, "3T26": 260}},
}
INDICADORES = ["receita_liquida", "lucro_liquido", "divida_liquida", "ebitda"]

# ---------- conjunto RUIM ----------
FERRAMENTAS_RUINS = [
    {
        "name": "buscar",
        "description": "Busca dados.",
        "input_schema": {"type": "object", "properties": {"q": {"type": "string"}}, "required": ["q"]},
    },
    {
        "name": "pegar_dados",
        "description": "Pega dados da base.",
        "input_schema": {"type": "object", "properties": {"x": {"type": "string"}}, "required": ["x"]},
    },
    agente.FERRAMENTAS[0],  # calculadora
]


def executar_ruim(nome, entrada):
    if nome == "calculadora":
        return agente.executar_ferramenta(nome, entrada)
    chave = entrada.get("q") or entrada.get("x") or ""
    if chave in BASE:
        return json.dumps(BASE[chave])
    if nome == "buscar":
        return json.dumps(BASE)  # na dúvida, devolve a base inteira
    return "Erro: KeyError 0"  # mensagem que não ajuda ninguém


# ---------- conjunto BOM ----------
FERRAMENTAS_BOAS = [
    {
        "name": "listar_empresas",
        "description": "Lista os tickers das empresas que existem na base de resultados trimestrais. Use antes de consultar, se não tiver certeza do ticker.",
        "input_schema": {"type": "object", "properties": {}},
    },
    {
        "name": "consultar_indicador",
        "description": (
            "Devolve UM indicador de UMA empresa em UM trimestre, em R$ milhões. "
            "Para comparar empresas ou períodos, chame uma vez por combinação."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "ticker": {"type": "string", "description": "Ticker da empresa, por exemplo 'MODL3'."},
                "indicador": {"type": "string", "enum": INDICADORES, "description": "Qual indicador."},
                "periodo": {"type": "string", "enum": ["3T25", "3T26"], "description": "Trimestre."},
            },
            "required": ["ticker", "indicador", "periodo"],
        },
    },
    agente.FERRAMENTAS[0],
]


def executar_boa(nome, entrada):
    if nome == "calculadora":
        return agente.executar_ferramenta(nome, entrada)
    if nome == "listar_empresas":
        return "Tickers: " + ", ".join(BASE)
    ticker = entrada["ticker"].upper()
    if ticker not in BASE:
        return f"Erro: o ticker '{ticker}' não existe na base. Tickers válidos: {', '.join(BASE)}."
    valor = BASE[ticker][entrada["indicador"]][entrada["periodo"]]
    return f"{ticker} {entrada['indicador']} {entrada['periodo']}: R$ {valor} milhões"


CONJUNTOS = {
    "ruim": (FERRAMENTAS_RUINS, executar_ruim),
    "bom": (FERRAMENTAS_BOAS, executar_boa),
}

PERGUNTAS = [
    ("Qual foi o lucro líquido da MODL3 no 3T26?", ["612"]),
    ("Qual era a dívida líquida da EXEM4 no 3T25?", ["3200"]),
    ("Qual empresa teve o maior crescimento percentual do lucro líquido do 3T25 para o 3T26?", ["TESTE3"]),
    ("Qual a soma da receita líquida das três empresas da base no 3T26?", ["8380"]),
    ("Qual a dívida líquida dividida pelo EBITDA da TESTE3 no 3T26?", ["1.35"]),
    ("Qual o EBITDA da XPTO3 no 3T26?", ["não"]),
]


def acertou(resposta, esperados):
    texto = resposta.lower().replace(",", ".")
    sem_milhar = resposta.lower().replace(".", "").replace(",", "")
    return all((e.lower() in texto) or (e.lower() in sem_milhar) for e in esperados)


if __name__ == "__main__":
    sistema = "Você analisa resultados de empresas. Use as ferramentas; responda em português, curto."
    placar = {nome: {"acertos": 0, "passos": 0, "entrada": 0, "custo": 0.0} for nome in CONJUNTOS}
    for pergunta, esperados in PERGUNTAS:
        for nome, (ferramentas, executor) in CONJUNTOS.items():
            for _ in range(REPETICOES):
                resposta = agente.rodar_agente(pergunta, ferramentas=ferramentas, executor=executor, sistema=sistema)
                p = placar[nome]
                p["acertos"] += acertou(resposta, esperados)
                p["passos"] += agente.ULTIMO["passos"]
                p["entrada"] += sum(e for e, _ in agente.ULTIMO["por_passo"])
                p["custo"] += agente.ULTIMO["custo"]
    total = len(PERGUNTAS) * REPETICOES
    print("\n=== RESULTADO ===")
    for nome, p in placar.items():
        print(
            f"{nome:5} acertos {p['acertos']}/{total}  passos {p['passos']}  "
            f"tokens de entrada {p['entrada']}  custo US$ {p['custo']:.4f}"
        )
