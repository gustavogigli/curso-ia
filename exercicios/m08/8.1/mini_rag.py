# Capítulo 8.1: o menor RAG possível, com busca por palavras em comum
# Teste local (sem chave): python mini_rag.py
# Com a API de verdade:    python mini_rag.py --api
import re
import sys

PRECO_ENTRADA = 0.10  # Haiku 5.5, US$ por milhão de tokens (prompts até 100 mil)
PRECO_SAIDA = 0.50

# ATENÇÃO: trechos FICTÍCIOS, escritos só para testar o código (não são atas reais).
TRECHOS = [
    "Em março, o Comitê reduziu a Selic em 0,25 ponto percentual, para 14,75% a.a.",
    "O Comitê avalia que a inflação de serviços segue pressionada.",
    "O hiato do produto permanece positivo, segundo as estimativas do Comitê.",
    "As expectativas de inflação para 2027 seguem acima da meta de 3%.",
]


def palavras(texto):
    return set(re.findall(r"\w+", texto.lower()))


def buscar(pergunta, trechos, k=2):
    # nota = quantas palavras o trecho tem em comum com a pergunta
    p = palavras(pergunta)
    notas = [(len(p & palavras(t)), i) for i, t in enumerate(trechos)]
    notas.sort(reverse=True)
    return [trechos[i] for nota, i in notas[:k] if nota > 0]


def montar_prompt(pergunta, achados):
    contexto = "\n".join(f"<trecho id={i + 1}>{t}</trecho>" for i, t in enumerate(achados))
    return (
        "Responda usando somente os trechos abaixo. "
        "Se a resposta não estiver neles, diga que não sabe.\n\n"
        f"{contexto}\n\nPergunta: {pergunta}"
    )


if __name__ == "__main__":
    pergunta = "O que o Comitê fez com a Selic em março?"
    achados = buscar(pergunta, TRECHOS)
    prompt = montar_prompt(pergunta, achados)
    print(prompt)
    tokens_estimados = len(prompt) // 4  # regra de bolso: 1 token ~ 4 caracteres
    print(f"\n~{tokens_estimados} tokens de entrada")
    print(f"custo estimado: US$ {(tokens_estimados * PRECO_ENTRADA + 150 * PRECO_SAIDA) / 1_000_000:.6f}")

    if "--api" in sys.argv:
        import anthropic

        client = anthropic.Anthropic()
        r = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}],
        )
        print("\n" + "".join(b.text for b in r.content if b.type == "text"))
        u = r.usage
        print(f"custo real: US$ {(u.input_tokens * PRECO_ENTRADA + u.output_tokens * PRECO_SAIDA) / 1_000_000:.6f}")
