"""7.2: uma chamada com ferramenta, vista de dentro. Imprime o JSON de ida e de volta.

Custo estimado (Haiku 5.5): chamada 1 com ~500 tokens de entrada e ~90 de saída; chamada 2 com ~650 de entrada e ~60 de saída:
(1.150 x 0,10 + 150 x 0,50) / 1.000.000 = US$ 0,00019.
"""
import json

import anthropic

PRECO_ENTRADA = 0.10
PRECO_SAIDA = 0.50

client = anthropic.Anthropic()

FERRAMENTAS = [
    {
        "name": "calculadora",
        "description": (
            "Calcula uma expressão aritmética com + - * / e parênteses. "
            "Use ponto como separador decimal. Exemplo: '(13.25 - 12.25) / 12.25 * 100'."
        ),
        "input_schema": {
            "type": "object",
            "properties": {"expressao": {"type": "string", "description": "A expressão a calcular."}},
            "required": ["expressao"],
        },
    }
]


def calculadora(expressao):
    # Atenção: eval() só é aceitável aqui porque restringimos os caracteres. O 7.3 troca por algo melhor.
    permitidos = set("0123456789.+-*/() ")
    if not set(expressao) <= permitidos or "**" in expressao:
        return "Erro: só números e + - * / ( ) são aceitos."
    return str(eval(expressao))


pergunta = "A meta da Selic foi de 12,25% para 13,25% a.a. em jan/2025. Qual foi a alta percentual relativa?"
mensagens = [{"role": "user", "content": pergunta}]
custo = 0.0

for chamada in (1, 2):
    resposta = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2048,
        tools=FERRAMENTAS,
        messages=mensagens,
    )
    uso = resposta.usage
    custo += (uso.input_tokens * PRECO_ENTRADA + uso.output_tokens * PRECO_SAIDA) / 1_000_000
    print(f"--- resposta {chamada}: stop_reason = {resposta.stop_reason}")
    print(json.dumps([b.model_dump(exclude_none=True) for b in resposta.content], ensure_ascii=False, indent=2))

    mensagens.append({"role": "assistant", "content": resposta.content})
    if resposta.stop_reason != "tool_use":
        break

    resultados = []
    for bloco in resposta.content:
        if bloco.type == "tool_use":
            saida = calculadora(**bloco.input)
            resultados.append({"type": "tool_result", "tool_use_id": bloco.id, "content": saida})
    print("--- enviado de volta:")
    print(json.dumps(resultados, ensure_ascii=False, indent=2))
    mensagens.append({"role": "user", "content": resultados})

print(f"\ncusto real: US$ {custo:.6f}")
