"""6.5: chat de terminal com vários turnos, prompt de sistema e custo acumulado.

Comandos: /limpar apaga a memória da conversa; sair encerra.
"""
import anthropic

PRECO_ENTRADA = 0.10  # US$ por milhão de tokens (Haiku 5.5, prompts até 100 mil)
PRECO_SAIDA = 0.50

SISTEMA = (
    "Você é um tutor de macroeconomia para um estudante de Economia do 3º semestre. "
    "Responda em português do Brasil, em no máximo 5 frases, com um exemplo numérico "
    "quando fizer sentido. Se não souber um dado, diga que não sabe."
)

client = anthropic.Anthropic()
historico = []  # lista de mensagens: a API não guarda nada entre chamadas
custo_total = 0.0

print("Chat com o Haiku 5.5. Digite /limpar para esquecer a conversa e sair para encerrar.")

while True:
    pergunta = input("\nVocê: ").strip()
    if pergunta.lower() == "sair":
        break
    if pergunta == "/limpar":
        historico = []
        print("Conversa apagada.")
        continue
    if pergunta == "":
        continue

    historico.append({"role": "user", "content": pergunta})

    resposta = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2048,
        system=SISTEMA,
        messages=historico,
    )

    texto = ""
    for bloco in resposta.content:
        if bloco.type == "text":
            texto += bloco.text

    print("\nClaude:", texto)

    # Guarda a resposta inteira (todos os blocos), como a documentação recomenda.
    historico.append({"role": "assistant", "content": resposta.content})

    uso = resposta.usage
    custo = (uso.input_tokens * PRECO_ENTRADA + uso.output_tokens * PRECO_SAIDA) / 1_000_000
    custo_total += custo
    print(f"[mensagens no histórico: {len(historico)} | entrada {uso.input_tokens} tokens | "
          f"saída {uso.output_tokens} tokens | turno US$ {custo:.6f} | acumulado US$ {custo_total:.6f}]")

print(f"\nTotal da conversa: US$ {custo_total:.6f}")
