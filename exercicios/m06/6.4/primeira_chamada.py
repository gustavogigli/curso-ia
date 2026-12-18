"""6.4: primeira chamada à Messages API com o Claude Haiku 5.5."""
import anthropic

# Preços do Haiku 5.5 (prompts até 100 mil tokens), em US$ por milhão de tokens.
PRECO_ENTRADA = 0.10
PRECO_SAIDA = 0.50

client = anthropic.Anthropic()  # lê a chave da variável ANTHROPIC_API_KEY

resposta = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=2048,
    messages=[
        {
            "role": "user",
            "content": "Explique em 3 frases o que é a taxa Selic e por que o Copom a altera.",
        }
    ],
)

for bloco in resposta.content:
    if bloco.type == "text":
        print(bloco.text)

uso = resposta.usage
custo = (uso.input_tokens * PRECO_ENTRADA + uso.output_tokens * PRECO_SAIDA) / 1_000_000

print()
print("motivo da parada:", resposta.stop_reason)
print("tokens de entrada:", uso.input_tokens)
print("tokens de saída:", uso.output_tokens)
print(f"custo real: US$ {custo:.6f}")
