"""6.9: prompt caching. Faz 3 perguntas sobre o mesmo PDF e mostra o cache funcionando.

Uso:  python cache_release.py weg-3t25.pdf
"""
import base64
import sys

import anthropic

# Haiku 5.5, prompts até 100 mil tokens, US$ por milhão de tokens.
P_ENTRADA = 0.10
P_ESCRITA_CACHE = 0.125  # escrita no cache de 5 minutos (1,25 x a entrada)
P_LEITURA_CACHE = 0.01   # leitura do cache (0,1 x a entrada)
P_SAIDA = 0.50

if len(sys.argv) != 2:
    raise SystemExit("Uso: python cache_release.py arquivo.pdf")

with open(sys.argv[1], "rb") as arquivo:
    pdf_base64 = base64.standard_b64encode(arquivo.read()).decode("utf-8")

documento = {
    "type": "document",
    "source": {"type": "base64", "media_type": "application/pdf", "data": pdf_base64},
    "cache_control": {"type": "ephemeral"},  # o cache vai até aqui (o PDF inteiro)
}

perguntas = [
    "Qual foi a receita operacional líquida do trimestre? Responda em uma frase.",
    "Qual foi o lucro líquido do trimestre? Responda em uma frase.",
    "Qual foi a margem EBITDA e como ela se comparou ao mesmo trimestre do ano anterior?",
]

client = anthropic.Anthropic()
total = 0.0

for numero, pergunta in enumerate(perguntas, start=1):
    resposta = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2048,
        messages=[
            {"role": "user", "content": [documento, {"type": "text", "text": pergunta}]}
        ],
    )
    uso = resposta.usage
    escrita = uso.cache_creation_input_tokens or 0
    leitura = uso.cache_read_input_tokens or 0
    normal = uso.input_tokens

    custo = (
        normal * P_ENTRADA
        + escrita * P_ESCRITA_CACHE
        + leitura * P_LEITURA_CACHE
        + uso.output_tokens * P_SAIDA
    ) / 1_000_000
    total += custo

    texto = "".join(b.text for b in resposta.content if b.type == "text")
    print(f"\nPergunta {numero}: {pergunta}\n{texto}")
    print(f"[entrada normal {normal} | escrita no cache {escrita} | leitura do cache {leitura} "
          f"| saída {uso.output_tokens} | US$ {custo:.5f}]")

print(f"\nTotal das 3 perguntas: US$ {total:.5f}")
