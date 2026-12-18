"""7.4: os cinco padrões de workflow do artigo "Building effective agents", no mesmo problema.

Problema: analisar o release de resultados do arquivo release.txt (texto fictício).
Uso: python padroes.py encadeamento|roteamento|paralelo|orquestrador|avaliador|todos

Custo estimado (Haiku 5.5): cada chamada tem ~600 tokens de entrada e ~300 de saída:
(600 x 0,10 + 300 x 0,50) / 1.000.000 = US$ 0,00021. Os cinco padrões somam de 14 a 18 chamadas: cerca de US$ 0,004.
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import anthropic

MODELO = "claude-haiku-5-5"
PRECO_ENTRADA, PRECO_SAIDA = 0.10, 0.50
PASTA = Path(__file__).resolve().parent
client = anthropic.Anthropic()


def chamar(prompt, sistema="Responda em português do Brasil, de forma curta e objetiva."):
    """Uma chamada ao modelo. Devolve (texto, custo em US$)."""
    resposta = client.messages.create(
        model=MODELO,
        max_tokens=2048,
        system=sistema,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": prompt}],
    )
    texto = "".join(b.text for b in resposta.content if b.type == "text")
    uso = resposta.usage
    custo = (uso.input_tokens * PRECO_ENTRADA + uso.output_tokens * PRECO_SAIDA) / 1_000_000
    return texto, custo


def ler(nome):
    return (PASTA / nome).read_text(encoding="utf-8")


# 1. Encadeamento: a saída de cada passo é a entrada do próximo, com uma checagem no meio.
def encadeamento(release):
    custo = 0.0
    numeros, c = chamar(
        f"Extraia do release, em linhas 'indicador: valor atual | valor anterior', só os números:\n\n{release}"
    )
    custo += c
    if "Receita" not in numeros:  # portão (gate): se a extração falhou, não segue
        return "Extração falhou: sem receita.", custo
    resumo, c = chamar(f"Com estes números, escreva um resumo de 3 linhas para um investidor:\n\n{numeros}")
    return resumo, custo + c


# 2. Roteamento: classifica a entrada e manda para um prompt especializado.
ESPECIALISTAS = {
    "resultado": "Você analisa resultados trimestrais. Calcule crescimento a/a e margem líquida.",
    "fato_relevante": "Você analisa fatos relevantes. Diga o que mudou e o impacto provável no balanço.",
}


def roteamento(texto):
    custo = 0.0
    categoria, c = chamar(
        "Classifique o documento em UMA palavra: resultado ou fato_relevante. "
        f"Responda só a palavra.\n\n{texto}"
    )
    custo += c
    categoria = categoria.strip().lower()
    if categoria not in ESPECIALISTAS:
        categoria = "resultado"  # caminho padrão quando a classificação sai estranha
    analise, c = chamar(texto, sistema=ESPECIALISTAS[categoria])
    return f"[rota: {categoria}]\n{analise}", custo + c


# 3. Paralelização (seccionamento): partes independentes ao mesmo tempo, depois junta.
ANGULOS = ["crescimento (receita e lucro)", "endividamento e despesa financeira", "riscos e pontos de atenção"]


def paralelo(release):
    def analisar(angulo):
        return chamar(f"Analise só o ângulo '{angulo}' deste release em 2 frases:\n\n{release}")

    with ThreadPoolExecutor(max_workers=3) as grupo:
        resultados = list(grupo.map(analisar, ANGULOS))
    partes = [texto for texto, _ in resultados]
    custo = sum(c for _, c in resultados)
    return "\n\n".join(f"* {a}: {p}" for a, p in zip(ANGULOS, partes)), custo


# 4. Orquestrador e trabalhadores: o modelo decide as subtarefas; outros executam; um sintetiza.
def orquestrador(release):
    plano, custo = chamar(
        "Quebre a análise deste release em 2 a 4 subtarefas independentes. "
        'Responda SÓ com uma lista JSON de textos, ex.: ["tarefa 1", "tarefa 2"].\n\n' + release
    )
    try:
        inicio, fim = plano.index("["), plano.rindex("]") + 1
        subtarefas = json.loads(plano[inicio:fim])[:4]
    except ValueError:  # json.JSONDecodeError é um tipo de ValueError
        subtarefas = ["Resuma crescimento e rentabilidade.", "Resuma endividamento."]
    respostas = []
    for tarefa in subtarefas:
        texto, c = chamar(f"Tarefa: {tarefa}\n\nRelease:\n{release}")
        custo += c
        respostas.append(f"- {tarefa}\n{texto}")
    final, c = chamar("Junte estes resultados parciais num parecer de 4 linhas:\n\n" + "\n\n".join(respostas))
    return final, custo + c


# 5. Avaliador e otimizador: um gera, outro critica, o primeiro melhora (até 2 rodadas).
def avaliador(release):
    custo = 0.0
    texto, c = chamar(f"Escreva um resumo de 3 linhas, com números, deste release:\n\n{release}")
    custo += c
    for rodada in range(1, 3):
        critica, c = chamar(
            "Confira o resumo contra o release. Se todo número do resumo existe no release e nada "
            "importante foi omitido, responda APROVADO. Senão, liste os problemas.\n\n"
            f"RELEASE:\n{release}\n\nRESUMO:\n{texto}"
        )
        custo += c
        print(f"  rodada {rodada}: {critica[:70]!r}")
        if "APROVADO" in critica.upper():
            break
        texto, c = chamar(f"Reescreva o resumo corrigindo estes problemas:\n{critica}\n\nRESUMO:\n{texto}\n\nRELEASE:\n{release}")
        custo += c
    return texto, custo


PADROES = {
    "encadeamento": (encadeamento, "release.txt"),
    "roteamento": (roteamento, "fato_relevante.txt"),
    "paralelo": (paralelo, "release.txt"),
    "orquestrador": (orquestrador, "release.txt"),
    "avaliador": (avaliador, "release.txt"),
}

if __name__ == "__main__":
    escolha = sys.argv[1] if len(sys.argv) > 1 else "todos"
    nomes = list(PADROES) if escolha == "todos" else [escolha]
    total = 0.0
    for nome in nomes:
        funcao, arquivo = PADROES[nome]
        print(f"===== {nome} =====")
        saida, custo = funcao(ler(arquivo))
        print(saida)
        print(f"custo: US$ {custo:.5f}\n")
        total += custo
    print(f"custo total: US$ {total:.5f}")
