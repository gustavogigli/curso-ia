"""6.11: calculadora de custo da API do Claude.

Exemplos:
  python calculadora_custo.py --arquivo prompt.txt --saida 500 --chamadas 1000
  python calculadora_custo.py --arquivo prompt.txt --modelo sonnet --lote --chamadas 1000
  python calculadora_custo.py --tokens 8000 --saida 300 --chamadas 500 --cache --offline
"""
import argparse

# US$ por milhão de tokens (platform.claude.com/docs/en/about-claude/pricing, 18/12/2026).
# "limite" é o tamanho do prompt a partir do qual o Haiku 5.5 cobra 5 vezes mais.
PRECOS = {
    "haiku": {"id": "claude-haiku-5-5", "entrada": 0.10, "saida": 0.50, "limite": 100_000},
    "sonnet": {"id": "claude-sonnet-5-5", "entrada": 2.00, "saida": 10.00, "limite": None},
    "opus": {"id": "claude-opus-5-5", "entrada": 4.00, "saida": 20.00, "limite": None},
}

MULT_ESCRITA_CACHE = 1.25  # escrita no cache de 5 minutos
MULT_LEITURA_CACHE = 0.10  # leitura do cache
DESCONTO_LOTE = 0.5        # Message Batches: 50%


def custo_chamada(modelo, entrada, saida, cache_escrita=0, cache_leitura=0, lote=False):
    """Custo em US$ de UMA chamada.

    entrada: tokens de entrada comuns; cache_escrita e cache_leitura: tokens de cache.
    """
    p = PRECOS[modelo]
    fator = 1.0
    prompt_total = entrada + cache_escrita + cache_leitura
    if p["limite"] is not None and prompt_total > p["limite"]:
        fator = 5.0  # o Haiku 5.5 cobra 5x tudo quando o prompt passa de 100 mil tokens
    if lote:
        fator *= DESCONTO_LOTE

    preco_entrada = p["entrada"] * fator
    preco_saida = p["saida"] * fator
    total = (
        entrada * preco_entrada
        + cache_escrita * preco_entrada * MULT_ESCRITA_CACHE
        + cache_leitura * preco_entrada * MULT_LEITURA_CACHE
        + saida * preco_saida
    )
    return total / 1_000_000


def custo_em_lote_de_chamadas(modelo, entrada, saida, chamadas, usa_cache=False, lote=False):
    """Custo de N chamadas com o mesmo prompt. Com cache: 1 escrita e N-1 leituras."""
    if not usa_cache:
        return chamadas * custo_chamada(modelo, entrada, saida, lote=lote)
    primeira = custo_chamada(modelo, 0, saida, cache_escrita=entrada, lote=lote)
    demais = custo_chamada(modelo, 0, saida, cache_leitura=entrada, lote=lote)
    return primeira + (chamadas - 1) * demais


def contar_tokens_oficial(modelo, texto):
    """Pergunta à API quantos tokens o texto tem (a contagem é grátis, mas precisa de chave)."""
    import anthropic

    client = anthropic.Anthropic()
    resposta = client.messages.count_tokens(
        model=PRECOS[modelo]["id"],
        messages=[{"role": "user", "content": texto}],
    )
    return resposta.input_tokens


def estimar_tokens_offline(texto):
    """Estimativa grosseira sem chave: cerca de 1 token a cada 3 caracteres em português."""
    return round(len(texto) / 3)


def principal():
    parser = argparse.ArgumentParser(description="Calculadora de custo da API do Claude")
    parser.add_argument("--arquivo", help="arquivo de texto com o prompt (UTF-8)")
    parser.add_argument("--tokens", type=int, help="tokens de entrada, se você já sabe")
    parser.add_argument("--saida", type=int, default=500, help="tokens de saída por chamada")
    parser.add_argument("--chamadas", type=int, default=1, help="quantas chamadas")
    parser.add_argument("--modelo", choices=list(PRECOS), default="haiku")
    parser.add_argument("--lote", action="store_true", help="usar a Batch API (50%% de desconto)")
    parser.add_argument("--cache", action="store_true", help="prompt idêntico em cache")
    parser.add_argument("--offline", action="store_true", help="estimar sem chamar a API")
    args = parser.parse_args()

    if args.tokens is not None:
        entrada = args.tokens
        origem = "informado por você"
    elif args.arquivo:
        with open(args.arquivo, encoding="utf-8") as arquivo:
            texto = arquivo.read()
        if args.offline:
            entrada = estimar_tokens_offline(texto)
            origem = "estimativa de 1 token a cada 3 caracteres"
        else:
            entrada = contar_tokens_oficial(args.modelo, texto)
            origem = "contagem oficial da API"
    else:
        parser.error("informe --arquivo ou --tokens")

    por_chamada = custo_chamada(args.modelo, entrada, args.saida, lote=args.lote)
    total = custo_em_lote_de_chamadas(
        args.modelo, entrada, args.saida, args.chamadas, usa_cache=args.cache, lote=args.lote
    )
    sem_otimizar = custo_em_lote_de_chamadas(args.modelo, entrada, args.saida, args.chamadas)

    print(f"modelo: {PRECOS[args.modelo]['id']}")
    print(f"tokens de entrada: {entrada} ({origem})")
    print(f"tokens de saída por chamada: {args.saida} (inclua o raciocínio do modelo)")
    print(f"custo de uma chamada sem otimizar: US$ {custo_chamada(args.modelo, entrada, args.saida):.6f}")
    if args.lote:
        print(f"custo de uma chamada em lote: US$ {por_chamada:.6f}")
    print(f"{args.chamadas} chamadas, sem otimizar: US$ {sem_otimizar:.4f}")
    print(f"{args.chamadas} chamadas, com as opções escolhidas: US$ {total:.4f}")
    if args.lote and args.cache:
        print("aviso: --lote e --cache juntos assumem que os descontos se acumulam; "
              "confirme na página de preços antes de contar com isso.")
    if sem_otimizar > 0:
        print(f"economia: {100 * (1 - total / sem_otimizar):.1f}%")


if __name__ == "__main__":
    principal()
