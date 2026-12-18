"""7.3: agente do zero. Loop manual com o SDK da Anthropic, sem framework.

Três ferramentas: calculadora, serie_bcb (SGS do Banco Central) e ler_arquivo.
Outros capítulos importam este arquivo: FERRAMENTAS, executar_ferramenta e rodar_agente.
"""
import ast
import json
import operator
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

import anthropic

# Preços em US$ por milhão de tokens (entrada, saída), prompts até 100 mil tokens.
PRECOS = {
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-opus-5-5": (4.00, 20.00),
}

# Única pasta que a ferramenta ler_arquivo pode abrir.
PASTA_PERMITIDA = Path(__file__).resolve().parent / "dados"

SISTEMA = (
    "Você é um assistente de análise econômica. Use as ferramentas para obter "
    "números exatos em vez de estimar de cabeça. Responda em português do Brasil, "
    "de forma curta, e diga de onde vieram os números."
)

FERRAMENTAS = [
    {
        "name": "calculadora",
        "description": (
            "Calcula uma expressão aritmética e devolve o resultado. Aceita números, "
            "+, -, *, /, ** (potência), % (resto), // (divisão inteira) e parênteses. "
            "Use ponto como separador decimal. Exemplo: '(13.25 + 12.25) / 2'. "
            "Não use para datas, textos ou funções como raiz ou log."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "expressao": {
                    "type": "string",
                    "description": "Expressão aritmética, por exemplo '1.0045 * 1.0056 - 1'.",
                }
            },
            "required": ["expressao"],
        },
    },
    {
        "name": "serie_bcb",
        "description": (
            "Busca uma série temporal do SGS (Sistema Gerenciador de Séries Temporais) "
            "do Banco Central do Brasil. Códigos comuns: 432 = meta da taxa Selic (% a.a., "
            "diária), 433 = IPCA (variação mensal, %), 1 = dólar comercial venda (R$, diária), "
            "24363 = IBC-Br (índice mensal). Devolve datas e valores. Séries diárias aceitam "
            "no máximo 10 anos por consulta. Se houver muitos pontos, devolve um resumo."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "codigo": {"type": "integer", "description": "Código da série no SGS, por exemplo 432."},
                "data_inicial": {"type": "string", "description": "Data inicial no formato dd/mm/aaaa."},
                "data_final": {"type": "string", "description": "Data final no formato dd/mm/aaaa."},
            },
            "required": ["codigo", "data_inicial", "data_final"],
        },
    },
    {
        "name": "ler_arquivo",
        "description": (
            "Lê um arquivo de texto (.txt, .md, .csv) da pasta de dados do projeto e devolve "
            "o conteúdo. Passe só o nome do arquivo, como 'release_exemplo.txt'. "
            "Não lê arquivos fora dessa pasta."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "nome": {"type": "string", "description": "Nome do arquivo dentro da pasta de dados."}
            },
            "required": ["nome"],
        },
    },
]

# ---------- ferramenta 1: calculadora (sem eval cru) ----------

OPERADORES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.FloorDiv: operator.floordiv,
}


def _avaliar(no):
    if isinstance(no, ast.Expression):
        return _avaliar(no.body)
    if isinstance(no, ast.Constant) and type(no.value) in (int, float):
        return no.value
    if isinstance(no, ast.UnaryOp) and isinstance(no.op, (ast.UAdd, ast.USub)):
        valor = _avaliar(no.operand)
        return valor if isinstance(no.op, ast.UAdd) else -valor
    if isinstance(no, ast.BinOp) and type(no.op) in OPERADORES:
        esquerda = _avaliar(no.left)
        direita = _avaliar(no.right)
        if isinstance(no.op, ast.Pow) and abs(direita) > 100:
            raise ValueError("expoente grande demais (máximo 100)")
        return OPERADORES[type(no.op)](esquerda, direita)
    raise ValueError("só são aceitos números, operadores aritméticos e parênteses")


def calculadora(expressao: str) -> str:
    arvore = ast.parse(expressao.strip(), mode="eval")
    resultado = _avaliar(arvore)
    return str(round(resultado, 10)) if isinstance(resultado, float) else str(resultado)


# ---------- ferramenta 2: série do Banco Central ----------

URL_SGS = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados?{consulta}"
MAX_PONTOS = 40


def baixar_json(url: str):
    pedido = urllib.request.Request(url, headers={"User-Agent": "curso-ia/1.0"})
    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        return json.loads(resposta.read().decode("utf-8"))


def formatar_serie(pontos: list) -> str:
    """Transforma a lista do SGS (data, valor) em texto curto para o modelo."""
    if not pontos:
        return "Sem dados nesse período. Confira o código da série e as datas."
    valores = [float(p["valor"]) for p in pontos]
    if len(pontos) <= MAX_PONTOS:
        linhas = [f'{p["data"]}: {p["valor"]}' for p in pontos]
        return f"{len(pontos)} pontos\n" + "\n".join(linhas)
    resumo = (
        f"{len(pontos)} pontos, de {pontos[0]['data']} a {pontos[-1]['data']}. "
        f"Primeiro: {pontos[0]['valor']}. Último: {pontos[-1]['valor']}. "
        f"Mínimo: {min(valores)}. Máximo: {max(valores)}. "
        f"Média simples: {sum(valores) / len(valores):.4f}.\n"
        "Últimos 5 pontos:\n"
    )
    return resumo + "\n".join(f'{p["data"]}: {p["valor"]}' for p in pontos[-5:])


def serie_bcb(codigo: int, data_inicial: str, data_final: str) -> str:
    for texto in (data_inicial, data_final):
        datetime.strptime(texto, "%d/%m/%Y")  # levanta ValueError se o formato estiver errado
    consulta = urllib.parse.urlencode(
        {"formato": "json", "dataInicial": data_inicial, "dataFinal": data_final}
    )
    url = URL_SGS.format(codigo=int(codigo), consulta=consulta)
    return formatar_serie(baixar_json(url))


# ---------- ferramenta 3: ler arquivo ----------


def ler_arquivo(nome: str) -> str:
    caminho = (PASTA_PERMITIDA / nome).resolve()
    if not caminho.is_relative_to(PASTA_PERMITIDA):
        raise PermissionError("só é permitido ler arquivos da pasta de dados")
    texto = caminho.read_text(encoding="utf-8")
    return texto[:8000]  # corta arquivos enormes para não encher o contexto


# ---------- despacho e loop ----------

FUNCOES = {"calculadora": calculadora, "serie_bcb": serie_bcb, "ler_arquivo": ler_arquivo}


def executar_ferramenta(nome: str, entrada: dict) -> str:
    """Roda a ferramenta. Nunca levanta erro: devolve 'Erro: ...' para o modelo ler."""
    if nome not in FUNCOES:
        return f"Erro: ferramenta '{nome}' não existe. Disponíveis: {', '.join(FUNCOES)}."
    try:
        return FUNCOES[nome](**entrada)
    except FileNotFoundError:
        return "Erro: arquivo não encontrado. Confira o nome."
    except urllib.error.HTTPError as erro:
        return f"Erro: o Banco Central respondeu HTTP {erro.code}. Reduza o período ou confira o código."
    except urllib.error.URLError as erro:
        return f"Erro: falha de conexão ({erro.reason})."
    except (ValueError, SyntaxError, TypeError, ZeroDivisionError, PermissionError, OverflowError) as erro:
        return f"Erro: {erro}"


# Números da última execução de rodar_agente (os capítulos 7.5, 7.8 e 7.19 leem daqui).
ULTIMO = {"custo": 0.0, "passos": 0, "por_passo": []}


def criar_cliente():
    return anthropic.Anthropic()


def custo_da_chamada(modelo: str, uso) -> float:
    """Custo em US$. Escrita no cache custa 1,25x a entrada; leitura do cache, 0,1x (capítulo 6.9)."""
    preco_entrada, preco_saida = PRECOS[modelo]
    escrita = getattr(uso, "cache_creation_input_tokens", 0) or 0
    leitura = getattr(uso, "cache_read_input_tokens", 0) or 0
    total = (
        uso.input_tokens * preco_entrada
        + escrita * preco_entrada * 1.25
        + leitura * preco_entrada * 0.1
        + uso.output_tokens * preco_saida
    )
    return total / 1_000_000


def texto_da_resposta(resposta) -> str:
    return "".join(b.text for b in resposta.content if b.type == "text")


def rodar_agente(
    pergunta: str,
    modelo: str = "claude-haiku-5-5",
    max_passos: int = 10,
    *,
    ferramentas=None,
    executor=None,
    sistema=None,
    historico=None,
    preparar=None,
    cache=False,
) -> str:
    """Roda o loop do agente e devolve a resposta final.

    Os seis parâmetros depois do `*` são opcionais e só os capítulos seguintes usam:
    ferramentas/executor/sistema trocam as peças do agente; historico guarda a conversa
    entre chamadas; preparar é uma função que pode editar as mensagens antes de cada passo;
    cache=True liga o cache de prompt automático (capítulo 7.8).
    """
    client = criar_cliente()
    ferramentas = FERRAMENTAS if ferramentas is None else ferramentas
    executor = executar_ferramenta if executor is None else executor
    sistema = SISTEMA if sistema is None else sistema
    mensagens = [] if historico is None else historico
    mensagens.append({"role": "user", "content": pergunta})

    ULTIMO.update(custo=0.0, passos=0, por_passo=[])

    for passo in range(1, max_passos + 1):
        if preparar is not None:
            preparar(mensagens)
        extras = {"cache_control": {"type": "ephemeral"}} if cache else {}
        resposta = client.messages.create(
            model=modelo,
            max_tokens=4096,
            system=sistema,
            tools=ferramentas,
            messages=mensagens,
            **extras,
        )
        custo = custo_da_chamada(modelo, resposta.usage)
        ULTIMO["custo"] += custo
        ULTIMO["passos"] = passo
        uso = resposta.usage
        entrada_total = uso.input_tokens + (getattr(uso, "cache_creation_input_tokens", 0) or 0) + (getattr(uso, "cache_read_input_tokens", 0) or 0)
        ULTIMO["por_passo"].append((entrada_total, uso.output_tokens))
        print(
            f"[passo {passo}] entrada={resposta.usage.input_tokens} "
            f"saída={resposta.usage.output_tokens} custo=US$ {custo:.6f} "
            f"parada={resposta.stop_reason}"
        )

        # Guarda a resposta inteira (inclusive blocos de raciocínio) no histórico.
        mensagens.append({"role": "assistant", "content": resposta.content})

        if resposta.stop_reason != "tool_use":
            print(f"[total] custo estimado: US$ {ULTIMO['custo']:.6f}")
            return texto_da_resposta(resposta)

        resultados = []
        for bloco in resposta.content:
            if bloco.type != "tool_use":
                continue
            saida = executor(bloco.name, bloco.input)
            print(f"  ferramenta {bloco.name}({json.dumps(bloco.input, ensure_ascii=False)}) -> {saida[:80]!r}")
            resultados.append(
                {
                    "type": "tool_result",
                    "tool_use_id": bloco.id,
                    "content": saida,
                    "is_error": saida.startswith("Erro:"),
                }
            )
        mensagens.append({"role": "user", "content": resultados})

    print(f"[total] custo estimado: US$ {ULTIMO['custo']:.6f}")
    return f"Parei depois de {max_passos} passos sem uma resposta final."


if __name__ == "__main__":
    pergunta = " ".join(sys.argv[1:]) or "A meta da Selic (série 432) subiu entre 29/01/2025 e 30/01/2025? Diga quanto, em pontos percentuais e em %."
    print(rodar_agente(pergunta))
