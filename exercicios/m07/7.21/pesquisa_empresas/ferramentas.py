"""Ferramentas do agente de pesquisa de empresas (projeto 4 do portfólio).

São quatro ferramentas "do cliente" (rodam na sua máquina) mais a busca na web, que roda nos servidores da Anthropic.
A calculadora e a série do BC vêm do agente do 7.3, copiadas aqui para o projeto ficar independente do curso.
"""
import ast
import json
import operator
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

PASTA_RELATORIOS = Path(__file__).resolve().parent / "relatorios"

DEFINICOES = [
    {
        "name": "registrar_dado",
        "description": (
            "Registra UM número bruto que você encontrou na web (receita, lucro, dívida, EBITDA...), com a fonte. "
            "Use antes de calcular ou citar o número no relatório. 'valor' em milhões de R$ quando for dinheiro. "
            "'fonte' deve ser a URL de uma página que apareceu na busca."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "nome": {"type": "string", "description": "Ex.: 'receita_liquida_3T26'."},
                "valor": {"type": "number"},
                "unidade": {"type": "string", "description": "Ex.: 'R$ milhões', '%', 'x'."},
                "fonte": {"type": "string", "description": "URL da página de onde veio o número."},
            },
            "required": ["nome", "valor", "unidade", "fonte"],
        },
    },
    {
        "name": "calculadora",
        "description": (
            "Calcula uma expressão aritmética (+, -, *, /, **, %, parênteses; ponto como decimal). "
            "Use para TODA conta: margens, crescimentos, alavancagem. Ex.: '612 / 4820 * 100'."
        ),
        "input_schema": {
            "type": "object",
            "properties": {"expressao": {"type": "string"}},
            "required": ["expressao"],
        },
    },
    {
        "name": "serie_bcb",
        "description": (
            "Série do SGS do Banco Central. Códigos: 432 = meta Selic (% a.a.), 433 = IPCA mensal (%), 1 = dólar venda (R$). "
            "Datas dd/mm/aaaa. Para o valor mais recente, peça um período curto que termine hoje (ex.: últimos 15 dias)."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "codigo": {"type": "integer"},
                "data_inicial": {"type": "string"},
                "data_final": {"type": "string"},
            },
            "required": ["codigo", "data_inicial", "data_final"],
        },
    },
    {
        "name": "salvar_relatorio",
        "description": (
            "Salva o relatório final em Markdown. Chame UMA vez, no fim. O relatório precisa ter as seções: "
            "'## Resumo', '## Indicadores', '## Contexto macro', '## Fontes', '## Limites'. "
            "Todo número do texto precisa ter sido registrado, calculado ou vindo do BC."
        ),
        "input_schema": {
            "type": "object",
            "properties": {"ticker": {"type": "string", "description": "Ex.: WEGE3"}, "markdown": {"type": "string"}},
            "required": ["ticker", "markdown"],
        },
    },
]

OPERADORES = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
              ast.Pow: operator.pow, ast.Mod: operator.mod}


def _avaliar(no):
    if isinstance(no, ast.Expression):
        return _avaliar(no.body)
    if isinstance(no, ast.Constant) and type(no.value) in (int, float):
        return no.value
    if isinstance(no, ast.UnaryOp) and isinstance(no.op, (ast.UAdd, ast.USub)):
        v = _avaliar(no.operand)
        return v if isinstance(no.op, ast.UAdd) else -v
    if isinstance(no, ast.BinOp) and type(no.op) in OPERADORES:
        a, b = _avaliar(no.left), _avaliar(no.right)
        if isinstance(no.op, ast.Pow) and abs(b) > 400:
            raise ValueError("expoente grande demais (máximo 400)")
        return OPERADORES[type(no.op)](a, b)
    raise ValueError("só são aceitos números, operadores aritméticos e parênteses")


class Sessao:
    """Guarda o que aconteceu numa execução: dados registrados, saídas de ferramentas e relatório."""

    def __init__(self):
        self.dados = []  # {"nome", "valor", "unidade", "fonte"}
        self.saidas_numericas = []  # textos devolvidos por calculadora e serie_bcb
        self.chamadas = []  # (nome, entrada, saída)
        self.relatorio = None
        self.relatorio_arquivo = None

    def executar(self, nome: str, entrada: dict) -> str:
        try:
            if nome == "registrar_dado":
                self.dados.append(dict(entrada))
                saida = f"Registrado: {entrada['nome']} = {entrada['valor']} {entrada['unidade']}."
            elif nome == "calculadora":
                valor = _avaliar(ast.parse(entrada["expressao"].strip(), mode="eval"))
                saida = str(round(valor, 6)) if isinstance(valor, float) else str(valor)
                self.saidas_numericas.append(saida)
            elif nome == "serie_bcb":
                saida = serie_bcb(**entrada)
                self.saidas_numericas.append(saida)
            elif nome == "salvar_relatorio":
                saida = self.salvar_relatorio(entrada["ticker"], entrada["markdown"])
            else:
                saida = f"Erro: ferramenta '{nome}' não existe."
        except urllib.error.URLError as erro:
            saida = f"Erro: falha ao falar com o Banco Central ({erro})."
        except Exception as erro:
            saida = f"Erro: {type(erro).__name__}: {erro}"
        self.chamadas.append((nome, entrada, saida))
        return saida

    def salvar_relatorio(self, ticker: str, markdown: str) -> str:
        if not re.fullmatch(r"[A-Za-z0-9]{4,6}", ticker):
            raise ValueError("ticker inválido (use algo como WEGE3)")
        PASTA_RELATORIOS.mkdir(exist_ok=True)
        caminho = PASTA_RELATORIOS / f"{ticker.upper()}_{datetime.now():%Y%m%d_%H%M%S}.md"
        caminho.write_text(markdown, encoding="utf-8")
        self.relatorio, self.relatorio_arquivo = markdown, caminho
        return f"Relatório salvo em {caminho.name}."


def serie_bcb(codigo: int, data_inicial: str, data_final: str) -> str:
    for texto in (data_inicial, data_final):
        datetime.strptime(texto, "%d/%m/%Y")
    consulta = urllib.parse.urlencode({"formato": "json", "dataInicial": data_inicial, "dataFinal": data_final})
    url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{int(codigo)}/dados?{consulta}"
    pontos = baixar_json(url)
    if not pontos:
        return "Sem dados nesse período. Confira o código e as datas."
    ultimos = pontos[-12:]
    return f"{len(pontos)} pontos. Últimos:\n" + "\n".join(f"{p['data']}: {p['valor']}" for p in ultimos)


def baixar_json(url: str):
    pedido = urllib.request.Request(url, headers={"User-Agent": "curso-ia/1.0"})
    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        return json.loads(resposta.read().decode("utf-8"))
