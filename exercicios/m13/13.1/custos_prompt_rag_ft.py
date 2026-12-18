"""13.1: compara o custo mensal de prompt longo, RAG e fine-tuning.
Todos os precos sao por milhao de tokens (MTok). Rode: python custos_prompt_rag_ft.py
Nao usa API nem chave: so conta."""

ENTRADA = 0.10   # US$ por MTok, Claude Haiku 5.5 (prompts ate 100 mil tokens)
SAIDA = 0.50     # US$ por MTok


def custo(tokens_entrada, tokens_saida, n_chamadas):
    """Custo em US$ de n_chamadas com os tokens dados em cada uma."""
    por_chamada = (tokens_entrada * ENTRADA + tokens_saida * SAIDA) / 1_000_000
    return por_chamada * n_chamadas


def main():
    chamadas = 10_000          # perguntas por mes
    saida = 300                # tokens da resposta
    pergunta = 100             # tokens da pergunta
    base = 60_000              # tokens da base de conhecimento (cabe no contexto)

    # A) prompt longo: toda a base vai em toda chamada (sem cache)
    a = custo(base + pergunta, saida, chamadas)
    # B) prompt longo com cache: leitura do cache custa 10% da entrada
    #    (conta simplificada: ignora a escrita do cache, feita uma vez a cada 5 min)
    b = custo(base * 0.10 + pergunta, saida, chamadas)
    # C) RAG: so 5 trechos de 400 tokens entram no prompt
    c = custo(5 * 400 + pergunta, saida, chamadas)

    print(f"A) prompt com tudo, sem cache : US$ {a:8.2f} por mes")
    print(f"B) prompt com tudo, com cache : US$ {b:8.2f} por mes")
    print(f"C) RAG (5 trechos de 400 tok) : US$ {c:8.2f} por mes")
    print(f"C custa {c / a:.1%} de A")

    # Ponto de equilibrio do fine-tuning: paga-se uma vez para o prompt ficar curto
    prompt_antes = 1_500       # prompt com instrucoes e exemplos
    prompt_depois = 100        # modelo ajustado precisa de quase nenhuma instrucao
    economia_por_chamada = (prompt_antes - prompt_depois) * ENTRADA / 1_000_000
    custo_ajuste = 25.0        # GPU alugada + tempo de preparar dados (suposicao)
    equilibrio = custo_ajuste / economia_por_chamada
    print(f"\nEconomia por chamada com fine-tuning: US$ {economia_por_chamada:.6f}")
    print(f"Equilibrio: {equilibrio:,.0f} chamadas")


if __name__ == "__main__":
    main()
