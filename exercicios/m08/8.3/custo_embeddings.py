# Capítulo 8.3: quanto custa gerar embeddings (só a conta, sem API)
# Rode com: python custo_embeddings.py
# Preços da Voyage AI em 18/12/2026, US$ por milhão de tokens (doc oficial da MongoDB/Voyage)
PRECOS = {"voyage-4-lite": 0.02, "voyage-4": 0.06, "voyage-4-large": 0.12}
TOKENS_GRATIS = 200_000_000  # primeiros 200 milhões de tokens por conta

n_atas, tokens_por_ata = 8, 10_000
tokens = n_atas * tokens_por_ata
print(f"{n_atas} atas x {tokens_por_ata} tokens = {tokens:,} tokens".replace(",", "."))
for modelo, preco in PRECOS.items():
    bruto = tokens * preco / 1_000_000
    print(f"{modelo:15} US$ {bruto:.4f} (sem camada grátis) | com a camada grátis: US$ 0.0000")

# para comparar: o mesmo texto lido uma vez por um LLM (Haiku 5.5, US$ 0,10 por milhão)
print(f"{'haiku-5-5':15} US$ {tokens * 0.10 / 1_000_000:.4f} só de entrada, lendo uma vez")
