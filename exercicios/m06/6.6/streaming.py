"""6.6: resposta em streaming, token a token, com tempo até a primeira palavra."""
import time

import anthropic

PRECO_ENTRADA = 0.10
PRECO_SAIDA = 0.50

client = anthropic.Anthropic()

inicio = time.time()
primeira_palavra = None

with client.messages.stream(
    model="claude-haiku-5-5",
    max_tokens=2048,
    messages=[
        {
            "role": "user",
            "content": "Escreva um parágrafo de 6 linhas explicando como um corte da Selic "
                       "afeta o preço das ações de empresas muito endividadas na B3.",
        }
    ],
) as stream:
    for pedaco in stream.text_stream:
        if primeira_palavra is None:
            primeira_palavra = time.time() - inicio
        print(pedaco, end="", flush=True)

    mensagem = stream.get_final_message()  # a mesma Message que create() devolveria

total = time.time() - inicio
uso = mensagem.usage
custo = (uso.input_tokens * PRECO_ENTRADA + uso.output_tokens * PRECO_SAIDA) / 1_000_000

print()
print(f"\nprimeira palavra após {primeira_palavra:.2f} s; resposta completa em {total:.2f} s")
print(f"tokens: entrada {uso.input_tokens}, saída {uso.output_tokens}; custo US$ {custo:.6f}")
