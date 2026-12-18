"""7.14: a mesma tarefa com 1 agente e com 3 agentes. Custo e qualidade lado a lado.

Tarefa: análise de crédito de uma empresa a partir do release de resultados (arquivo do 7.3).
  - 1 agente: o agente do 7.3, com as 3 ferramentas, faz tudo.
  - 3 agentes (orquestrador e trabalhadores): extrator (lê o arquivo) -> calculista (calculadora) -> redator (sem ferramentas).
    O "orquestrador" é código Python comum: um workflow, não um agente (capítulo 7.4).

Uso (precisa de ANTHROPIC_API_KEY; custo total das duas versões: cerca de US$ 0,004 com o Haiku 5.5):
    python multiagente.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.3"))
import agente as base  # noqa: E402

TAREFA = (
    "Leia o arquivo release_exemplo.txt e faça uma análise de crédito curta da empresa. Calcule: "
    "(1) margem líquida do 3T26 (lucro líquido / receita líquida); (2) crescimento da receita contra o 3T25; "
    "(3) dívida líquida / EBITDA anualizado (EBITDA do trimestre x 4); (4) cobertura de juros "
    "(EBITDA do trimestre / despesas financeiras líquidas). Conclua em 3 frases se a empresa parece confortável."
)

# Valores corretos (conferidos à mão) e tolerância: o "gabarito" da tarefa.
GABARITO = {
    "margem líquida (%)": (612 / 4820 * 100, 0.1),  # 12,70
    "crescimento da receita (%)": ((4820 / 4310 - 1) * 100, 0.1),  # 11,83
    "dívida líquida / EBITDA anualizado": (6100 / (1250 * 4), 0.02),  # 1,22
    "cobertura de juros": (1250 / 310, 0.02),  # 4,03
}


def numeros_do_texto(texto: str) -> list:
    """Extrai todos os números do texto, aceitando '12,7' e '12.7'."""
    achados = re.findall(r"\d+(?:[.,]\d+)?", texto.replace(".000", "000"))
    return [float(a.replace(",", ".")) for a in achados]


def avaliar(texto: str) -> dict:
    """Para cada indicador do gabarito, diz se há um número no texto dentro da tolerância."""
    numeros = numeros_do_texto(texto)
    return {nome: any(abs(n - alvo) <= tol for n in numeros) for nome, (alvo, tol) in GABARITO.items()}


def ferramentas_de(*nomes):
    return [f for f in base.FERRAMENTAS if f["name"] in nomes]


def rodar_um_agente(modelo: str = "claude-haiku-5-5") -> dict:
    resposta = base.rodar_agente(TAREFA, modelo=modelo)
    return {"texto": resposta, "custo": base.ULTIMO["custo"], "chamadas_ao_modelo": base.ULTIMO["passos"]}


def rodar_tres_agentes(modelo: str = "claude-haiku-5-5") -> dict:
    custo, chamadas = 0.0, 0

    def trabalhador(sistema: str, pergunta: str, nomes_ferramentas: list) -> str:
        nonlocal custo, chamadas
        ferramentas = ferramentas_de(*nomes_ferramentas)
        texto = base.rodar_agente(pergunta, modelo=modelo, ferramentas=ferramentas, sistema=sistema)
        custo += base.ULTIMO["custo"]
        chamadas += base.ULTIMO["passos"]
        return texto

    # Etapa 1: extrator. Só enxerga o arquivo.
    numeros = trabalhador(
        "Você extrai números de documentos. Liste só os números do arquivo, um por linha, no formato 'nome: valor unidade'. Não calcule nada.",
        "Leia release_exemplo.txt e liste todos os números.",
        ["ler_arquivo"],
    )
    # Etapa 2: calculista. Recebe os números do extrator e só enxerga a calculadora.
    indicadores = trabalhador(
        "Você calcula indicadores financeiros. Use SEMPRE a calculadora; nunca calcule de cabeça. Mostre cada conta e o resultado.",
        f"Números do release:\n{numeros}\n\nCalcule:\n{TAREFA.split('Calcule:')[1].split('Conclua')[0]}",
        ["calculadora"],
    )
    # Etapa 3: redator. Sem ferramentas: só junta o que recebeu.
    nota = trabalhador(
        "Você é analista de crédito. Escreva a conclusão com base APENAS nos indicadores recebidos.",
        f"Indicadores:\n{indicadores}\n\nEscreva a análise de crédito: os 4 indicadores e uma conclusão de 3 frases.",
        [],
    )
    return {"texto": nota, "custo": custo, "chamadas_ao_modelo": chamadas, "intermediarios": {"numeros": numeros, "indicadores": indicadores}}


def comparar(modelo: str = "claude-haiku-5-5") -> None:
    linhas = []
    for nome, funcao in [("1 agente", rodar_um_agente), ("3 agentes", rodar_tres_agentes)]:
        r = funcao(modelo)
        notas = avaliar(r["texto"])
        linhas.append((nome, r["chamadas_ao_modelo"], r["custo"], sum(notas.values()), len(notas)))
    print(f"\n{'versão':<12}{'chamadas':>10}{'custo (US$)':>14}{'acertos':>10}")
    for nome, chamadas, custo, acertos, total in linhas:
        print(f"{nome:<12}{chamadas:>10}{custo:>14.6f}{acertos:>7}/{total}")


if __name__ == "__main__":
    comparar()
