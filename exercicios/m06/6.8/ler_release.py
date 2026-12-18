"""6.8: lê um release de resultados em PDF (WEG, 3T25) e responde perguntas.

Uso:  python ler_release.py weg-3t25.pdf
"""
import base64
import sys

import anthropic

PRECO_ENTRADA = 0.10  # válido para prompts até 100 mil tokens
PRECO_SAIDA = 0.50
LIMITE_TOKENS = 100_000  # acima disso o Haiku 5.5 cobra 5 vezes mais: o script recusa

if len(sys.argv) != 2:
    raise SystemExit("Uso: python ler_release.py arquivo.pdf")

with open(sys.argv[1], "rb") as arquivo:
    pdf_base64 = base64.standard_b64encode(arquivo.read()).decode("utf-8")

documento = {
    "type": "document",
    "source": {"type": "base64", "media_type": "application/pdf", "data": pdf_base64},
}
pergunta = (
    "Com base só neste release, preencha: receita operacional líquida, lucro líquido, "
    "EBITDA e margem EBITDA do trimestre, cada um com a variação sobre o mesmo trimestre "
    "do ano anterior. Indique a página de onde tirou cada número. "
    "Se algo não estiver no documento, escreva 'não consta'."
)
mensagens = [{"role": "user", "content": [documento, {"type": "text", "text": pergunta}]}]

client = anthropic.Anthropic()

# Contar tokens é grátis e mostra o custo da entrada antes de pagar pela resposta.
contagem = client.messages.count_tokens(model="claude-haiku-5-5", messages=mensagens)
custo_entrada = contagem.input_tokens * PRECO_ENTRADA / 1_000_000
print(f"entrada estimada: {contagem.input_tokens} tokens = US$ {custo_entrada:.4f}")
if contagem.input_tokens > LIMITE_TOKENS:
    raise SystemExit("Entrada acima de 100 mil tokens: o preço sobe 5x. Abortando.")

resposta = client.messages.create(
    model="claude-haiku-5-5", max_tokens=2048, messages=mensagens
)

for bloco in resposta.content:
    if bloco.type == "text":
        print(bloco.text)

uso = resposta.usage
custo = (uso.input_tokens * PRECO_ENTRADA + uso.output_tokens * PRECO_SAIDA) / 1_000_000
print(f"\ntokens: entrada {uso.input_tokens}, saída {uso.output_tokens}; custo real US$ {custo:.4f}")
