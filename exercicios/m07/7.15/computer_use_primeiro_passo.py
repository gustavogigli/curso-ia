"""7.15: o PRIMEIRO passo do computer use: pede ao modelo uma ação, mas NÃO executa nada na sua tela.

Mostra (1) o tamanho do custo fixo do toolset (cerca de 4.500 tokens de entrada) e (2) a primeira ação
que o modelo pediria (normalmente `screenshot`). Para um agente completo você precisaria de um container
ou VM que execute as ações e devolva capturas de tela: o capítulo 7.15 explica por que não fazemos isso na sua máquina.

Custo: ~4.600 tokens de entrada x US$ 0,10/MTok + ~100 de saída x US$ 0,50/MTok = cerca de US$ 0,0005.
"""
import anthropic

MODELO = "claude-haiku-5-5"
PRECO_ENTRADA, PRECO_SAIDA = 0.10, 0.50


def pedir_primeiro_passo(client) -> object:
    return client.messages.create(
        model=MODELO,
        max_tokens=1024,
        tools=[{"type": "computer_toolset_20260801"}],  # um único item dá ao modelo 17 ferramentas (screenshot, left_click, type...)
        messages=[{"role": "user", "content": "Abra o bloco de notas e escreva a meta atual da Selic."}],
    )


def resumir(resposta) -> None:
    for bloco in resposta.content:
        if bloco.type == "text":
            print("texto:", bloco.text)
        elif bloco.type == "tool_use":
            print(f"ação pedida: {bloco.name}({bloco.input}) toolset={getattr(bloco, 'toolset_name', None)}")
    uso = resposta.usage
    custo = (uso.input_tokens * PRECO_ENTRADA + uso.output_tokens * PRECO_SAIDA) / 1_000_000
    print(f"parada={resposta.stop_reason} entrada={uso.input_tokens} saída={uso.output_tokens} custo=US$ {custo:.6f}")


if __name__ == "__main__":
    resumir(pedir_primeiro_passo(anthropic.Anthropic()))
