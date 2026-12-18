"""13.8: compara o nivel de esforco (effort) do Claude Haiku 5.5 numa pergunta de raciocinio, mostrando
tokens de raciocinio, tokens de saida e custo. Precisa de ANTHROPIC_API_KEY (capitulo 6.3).
Custo estimado: menos de US$ 0,01 por execucao (3 chamadas; veja a conta no capitulo 13.8).
Uso: python efeito_esforco.py          (roda low, medium e high)
Teste local sem chave: python efeito_esforco.py --simulado"""
import sys

PRECO_ENTRADA = 0.10   # US$ por MTok (Haiku 5.5, prompts ate 100 mil tokens)
PRECO_SAIDA = 0.50     # US$ por MTok; tokens de raciocinio contam como saida

PERGUNTA = (
    "Um titulo paga cupom de 10% ao ano, uma vez por ano, tem valor de face de R$ 1.000 e vence em 3 anos. "
    "A taxa de desconto e 12% ao ano. Calcule o preco justo, mostrando as contas, e diga se negocia com "
    "agio ou desagio."
)


def custo(entrada, saida):
    """saida ja inclui os tokens de raciocinio."""
    return (entrada * PRECO_ENTRADA + saida * PRECO_SAIDA) / 1_000_000


def chamar(cliente, esforco):
    resposta = cliente.messages.create(
        model="claude-haiku-5-5",
        max_tokens=4000,                       # teto TOTAL: raciocinio + resposta
        thinking={"type": "adaptive"},         # o modelo decide quando e quanto pensar
        output_config={"effort": esforco},     # low, medium, high, xhigh ou max
        messages=[{"role": "user", "content": PERGUNTA}],
    )
    uso = resposta.usage
    pensou = getattr(uso.output_tokens_details, "thinking_tokens", None) if uso.output_tokens_details else None
    texto = [b.text for b in resposta.content if b.type == "text"][-1]
    return texto, uso.input_tokens, uso.output_tokens, pensou


def main():
    simulado = "--simulado" in sys.argv
    if not simulado:
        import anthropic
        cliente = anthropic.Anthropic()
    total = 0.0
    for esforco in ("low", "medium", "high"):
        if simulado:
            ent, sai, pensou = 90, {"low": 350, "medium": 900, "high": 2400}[esforco], None
            texto = "(resposta simulada)"
        else:
            texto, ent, sai, pensou = chamar(cliente, esforco)
        c = custo(ent, sai)
        total += c
        print(f"effort={esforco:6s} entrada={ent:5d} saida={sai:5d} raciocinio={pensou} custo=US$ {c:.6f}")
    print(f"total: US$ {total:.6f}")


if __name__ == "__main__":
    main()
