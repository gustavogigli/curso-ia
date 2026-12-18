"""7.11: um subagente em Python puro, em poucas linhas.

O agente principal tem uma ferramenta `delegar_leitura`. Cada chamada dela roda OUTRO agente (o loop do 7.3), com
contexto limpo, que lê um arquivo inteiro e devolve só um resumo de poucas linhas. O arquivo grande nunca entra no
contexto do agente principal.

Uso: python subagente_python.py
Custo estimado (Haiku 5.5): 3 subagentes de 2 chamadas (~4.100 tokens de entrada e ~200 de saída cada) + o principal
(4 chamadas, ~5.000 tokens de entrada e ~600 de saída): (12.300 + 5.000) x 0,10 + (600 + 600) x 0,50, tudo dividido
por 1.000.000 = US$ 0,0023.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.3"))
import agente  # noqa: E402

agente.PASTA_PERMITIDA = Path(__file__).resolve().parent.parent / "7.8" / "dados_longos"

SISTEMA_SUB = (
    "Você lê UM arquivo e extrai só o que foi pedido. Use a ferramenta ler_arquivo. "
    "Responda em no máximo 3 linhas, com os números exatos e a unidade. Não comente o resto do texto."
)
SISTEMA_PRINCIPAL = (
    "Você é um analista. Para ler arquivos, use delegar_leitura (uma chamada por arquivo). "
    "Para contas, use a calculadora. Responda em português, curto."
)
LER_ARQUIVO = next(f for f in agente.FERRAMENTAS if f["name"] == "ler_arquivo")
DELEGAR = {
    "name": "delegar_leitura",
    "description": (
        "Entrega a UM subagente a leitura de UM arquivo da pasta de dados e devolve só um resumo de até 3 linhas. "
        "Use para extrair números de arquivos grandes sem encher o seu contexto. Diga exatamente o que extrair."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "arquivo": {"type": "string", "description": "Nome do arquivo, por exemplo 'release_A.txt'."},
            "o_que_extrair": {"type": "string", "description": "Por exemplo: 'receita líquida e lucro líquido do trimestre'."},
        },
        "required": ["arquivo", "o_que_extrair"],
    },
}


def delegar_leitura(arquivo, o_que_extrair):
    salvo = {k: list(v) if isinstance(v, list) else v for k, v in agente.ULTIMO.items()}  # contadores do principal
    resumo = agente.rodar_agente(
        f"Arquivo: {arquivo}\nExtraia: {o_que_extrair}",
        sistema=SISTEMA_SUB,
        ferramentas=[LER_ARQUIVO],
        max_passos=4,
    )
    custo_sub = agente.ULTIMO["custo"]
    agente.ULTIMO.update(salvo)  # devolve os contadores do principal...
    agente.ULTIMO["custo"] += custo_sub  # ...somando o que o subagente gastou
    return resumo


def executor(nome, entrada):
    if nome == "delegar_leitura":
        try:
            return delegar_leitura(**entrada)
        except TypeError as erro:
            return f"Erro: parâmetros inválidos ({erro})."
    return agente.executar_ferramenta(nome, entrada)


PERGUNTA = (
    "Nos arquivos release_A.txt, release_B.txt e release_C.txt, qual a soma da receita líquida e a soma do "
    "lucro líquido do 3T26? Use a calculadora para somar."
)

if __name__ == "__main__":
    resposta = agente.rodar_agente(
        PERGUNTA,
        sistema=SISTEMA_PRINCIPAL,
        ferramentas=[DELEGAR, agente.FERRAMENTAS[0]],
        executor=executor,
    )
    print(resposta)
    print("entrada por passo do agente principal:", [e for e, _ in agente.ULTIMO["por_passo"]])
    print(f"custo total (principal + subagentes): US$ {agente.ULTIMO['custo']:.5f}")
