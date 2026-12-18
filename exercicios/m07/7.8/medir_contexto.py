"""7.8: mede os tokens por passo do agente e testa três cortes de contexto.

Tarefa: ler três releases longos (fictícios) e somar receita e lucro. Variantes:
  base    : ler_arquivo devolve o arquivo todo (até 8.000 caracteres) e tudo fica no histórico
  buscar  : troca ler_arquivo por buscar_no_arquivo, que devolve só as linhas com o termo
  limpar  : como a base, mas apaga do histórico os resultados de ferramenta antigos
  cache   : como a base, com cache de prompt automático

Custo estimado (Haiku 5.5): a base faz ~4 chamadas com 3.000 a 12.000 tokens de entrada cada (~28.000 no total):
(28.000 x 0,10 + 4 x 300 x 0,50) / 1.000.000 = US$ 0,0034. As quatro variantes juntas: cerca de US$ 0,01.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.3"))
import agente  # noqa: E402

PASTA = Path(__file__).resolve().parent / "dados_longos"
agente.PASTA_PERMITIDA = PASTA

EMPRESAS = {"release_A.txt": (4820, 612), "release_B.txt": (2310, 129), "release_C.txt": (1250, 110)}
ENCHIMENTO = (
    "A administração segue acompanhando o cenário macroeconômico, o custo de capital e a evolução da demanda "
    "nos mercados em que atua, mantendo disciplina na alocação de recursos e foco na geração de caixa. "
)


def gerar_arquivos():
    """Cria três releases fictícios de ~7.500 caracteres, com os números no começo."""
    PASTA.mkdir(exist_ok=True)
    for nome, (receita, lucro) in EMPRESAS.items():
        cabecalho = (
            f"RELEASE DE RESULTADOS 3T26 ({nome}, texto fictício)\n"
            f"Receita líquida do trimestre: R$ {receita} milhões\n"
            f"Lucro líquido do trimestre: R$ {lucro} milhões\n\n"
        )
        corpo = (ENCHIMENTO * 40)[: 7500 - len(cabecalho)]
        (PASTA / nome).write_text(cabecalho + corpo, encoding="utf-8")


FERRAMENTA_BUSCAR = {
    "name": "buscar_no_arquivo",
    "description": (
        "Devolve só as linhas de um arquivo da pasta de dados que contêm o termo (sem diferenciar maiúsculas). "
        "Use termos como 'receita líquida' ou 'lucro líquido'. Prefira esta ferramenta a ler o arquivo inteiro."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "nome": {"type": "string", "description": "Nome do arquivo, por exemplo 'release_A.txt'."},
            "termo": {"type": "string", "description": "Trecho a procurar."},
        },
        "required": ["nome", "termo"],
    },
}


def buscar_no_arquivo(nome, termo):
    texto = agente.ler_arquivo(nome)
    achadas = [linha for linha in texto.splitlines() if termo.lower() in linha.lower()]
    return "\n".join(achadas[:5]) or "Nenhuma linha contém esse termo."


def executor_buscar(nome, entrada):
    if nome == "buscar_no_arquivo":
        try:
            return buscar_no_arquivo(**entrada)
        except (FileNotFoundError, PermissionError) as erro:
            return f"Erro: {erro}"
    return agente.executar_ferramenta(nome, entrada)


def limpar_resultados_antigos(mensagens, manter=1):
    """Troca o conteúdo dos tool_result antigos (todos menos os últimos `manter`) por um aviso curto."""
    indices = [
        i for i, m in enumerate(mensagens)
        if m["role"] == "user" and isinstance(m["content"], list)
        and any(isinstance(b, dict) and b.get("type") == "tool_result" for b in m["content"])
    ]
    for i in indices[:-manter]:
        for bloco in mensagens[i]["content"]:
            if len(str(bloco["content"])) > 200:
                bloco["content"] = "[resultado antigo removido para economizar contexto]"


SISTEMA = (
    agente.SISTEMA + " Leia um arquivo por vez e escreva em uma linha o que anotou antes de ler o próximo. "
    "Se precisar de um número que já anotou, use a anotação."
)
PERGUNTA = (
    "Nos arquivos release_A.txt, release_B.txt e release_C.txt, qual a soma da receita líquida e a soma do "
    "lucro líquido do 3T26? Use a calculadora."
)
ESPERADO = ["8380", "851"]

VARIANTES = {
    "base": dict(),
    "buscar": dict(ferramentas=[FERRAMENTA_BUSCAR, agente.FERRAMENTAS[0]], executor=executor_buscar),
    "limpar": dict(preparar=limpar_resultados_antigos),
    "cache": dict(cache=True),
}

if __name__ == "__main__":
    gerar_arquivos()
    linhas = []
    for nome, extras in VARIANTES.items():
        print(f"\n===== {nome} =====")
        resposta = agente.rodar_agente(PERGUNTA, sistema=SISTEMA, **extras)
        texto = resposta.replace(".", "").replace(",", "")
        certo = all(e in texto for e in ESPERADO)
        entradas = [e for e, _ in agente.ULTIMO["por_passo"]]
        linhas.append((nome, certo, entradas, agente.ULTIMO["custo"]))
    print("\n=== RESUMO ===")
    base = linhas[0][3]
    for nome, certo, entradas, custo in linhas:
        print(f"{nome:7} certo={certo}  entrada por passo={entradas}  soma={sum(entradas)}  "
              f"custo US$ {custo:.5f}  ({custo / base:.0%} da base)")
