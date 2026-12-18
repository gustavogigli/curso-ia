"""6.10: confere o lote e, quando terminar, mostra os resultados e o custo (com 50% de desconto)."""
import anthropic

# Haiku 5.5 no lote: metade do preço normal. US$ por milhão de tokens.
P_ENTRADA_LOTE = 0.05
P_SAIDA_LOTE = 0.25

with open("lote_id.txt", encoding="utf-8") as arquivo:
    lote_id = arquivo.read().strip()

client = anthropic.Anthropic()
lote = client.messages.batches.retrieve(lote_id)
print("status:", lote.processing_status)
print("contagens:", lote.request_counts)

if lote.processing_status != "ended":
    raise SystemExit("Ainda processando. Rode de novo daqui a alguns minutos.")

custo_total = 0.0
for item in client.messages.batches.results(lote_id):
    resultado = item.result
    if resultado.type == "succeeded":
        mensagem = resultado.message
        texto = "".join(b.text for b in mensagem.content if b.type == "text").strip()
        uso = mensagem.usage
        custo_total += (uso.input_tokens * P_ENTRADA_LOTE + uso.output_tokens * P_SAIDA_LOTE) / 1_000_000
        print(f"{item.custom_id}: {texto}")
    else:
        print(f"{item.custom_id}: não deu certo ({resultado.type})")

print(f"\ncusto total do lote: US$ {custo_total:.6f}")
