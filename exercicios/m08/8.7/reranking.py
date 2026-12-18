# Capítulo 8.7: reranking com um LLM (Haiku 5.5) e com um cross-encoder aberto
# Rode a parte local (sem chave) com: python reranking.py
# Rode com a API de verdade com:      python reranking.py --api
import json
import re
import sys

PRECO_ENTRADA = 0.10  # US$ por milhão de tokens (Haiku 5.5)
PRECO_SAIDA = 0.50

PERGUNTA = "O que o Copom decidiu sobre a Selic?"
CANDIDATOS = [
    "A inflação de serviços segue pressionada pelo mercado de trabalho.",
    "O Comitê decidiu, por unanimidade, manter a taxa Selic em 15,00% a.a.",
    "O IPCA acumulado em 12 meses ficou acima do teto da meta.",
    "A Selic é a taxa básica de juros da economia brasileira.",
    "O time venceu a final do campeonato.",
]


def montar_prompt(pergunta, candidatos, top_n):
    # numera os candidatos de 1 a N e pede só uma lista JSON de números
    linhas = [f"[{i}] {texto}" for i, texto in enumerate(candidatos, start=1)]
    return (
        f"Pergunta: {pergunta}\n\n"
        "Trechos candidatos:\n" + "\n".join(linhas) + "\n\n"
        f"Escolha os {top_n} trechos que melhor respondem à pergunta, do mais "
        "útil para o menos útil. Responda somente com uma lista JSON de números, "
        "por exemplo [3, 1]."
    )


def ler_ranking(texto, n_candidatos):
    # extrai a primeira lista [..] do texto e descarta números inválidos
    achado = re.search(r"\[[^\]]*\]", texto)
    if not achado:
        return []
    try:
        numeros = json.loads(achado.group(0))
    except json.JSONDecodeError:
        return []
    vistos = []
    for n in numeros:
        if isinstance(n, int) and 1 <= n <= n_candidatos and n not in vistos:
            vistos.append(n)
    return [n - 1 for n in vistos]  # volta para índice começando em 0


def custo(tokens_entrada, tokens_saida):
    return (tokens_entrada * PRECO_ENTRADA + tokens_saida * PRECO_SAIDA) / 1_000_000


if __name__ == "__main__":
    prompt = montar_prompt(PERGUNTA, CANDIDATOS, top_n=2)
    print(prompt)

    # teste local: respostas de exemplo, sem chamar a API
    print("\nparse 1:", ler_ranking("[2, 4]", 5))
    print("parse 2:", ler_ranking("Os melhores são [2, 4, 4, 9].", 5))
    print("parse 3:", ler_ranking("não sei", 5))

    if "--api" in sys.argv:
        import anthropic

        client = anthropic.Anthropic()
        resposta = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=1024,
            output_config={"effort": "low"},
            messages=[{"role": "user", "content": prompt}],
        )
        texto = "".join(b.text for b in resposta.content if b.type == "text")
        indices = ler_ranking(texto, len(CANDIDATOS))
        print("\nresposta do modelo:", texto)
        for i in indices:
            print("  ->", CANDIDATOS[i])
        u = resposta.usage
        print(f"tokens: {u.input_tokens} entrada, {u.output_tokens} saída")
        print(f"custo real: US$ {custo(u.input_tokens, u.output_tokens):.6f}")
