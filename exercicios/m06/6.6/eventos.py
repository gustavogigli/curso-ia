"""6.6: mostra os eventos crus do streaming, na ordem em que chegam."""
import anthropic

client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-haiku-5-5",
    max_tokens=2048,
    messages=[{"role": "user", "content": "Em uma frase: o que é a meta de inflação?"}],
) as stream:
    for evento in stream:
        if evento.type == "content_block_delta":
            print(evento.type, "->", evento.delta.type)
        else:
            print(evento.type)
