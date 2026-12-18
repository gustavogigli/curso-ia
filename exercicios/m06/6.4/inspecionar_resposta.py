"""6.4: mostra a resposta completa em JSON, para você ver cada campo."""
import anthropic

client = anthropic.Anthropic()

resposta = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=2048,
    messages=[{"role": "user", "content": "Em uma frase: o que é o IPCA?"}],
)

print(resposta.model_dump_json(indent=2))
