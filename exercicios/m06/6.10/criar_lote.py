"""6.10: envia um lote (Message Batches) que classifica manchetes e grava o id do lote."""
import anthropic
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request

# Manchetes FICTÍCIAS, escritas para o curso.
MANCHETES = [
    "Copom mantém Selic e sinaliza cautela com a inflação de serviços",
    "IPCA de novembro vem abaixo do esperado e reforça aposta em cortes de juros",
    "Petrobras anuncia aumento de dividendos após lucro recorde no trimestre",
    "Varejista da B3 pede recuperação extrajudicial com dívida de R$ 3 bilhões",
    "Dólar sobe 2% com tensão fiscal e Ibovespa fecha em queda",
    "Banco reporta lucro 10% menor e eleva provisão para calotes",
]

PROMPT = (
    "Classifique o sentimento da manchete para um investidor brasileiro de ações. "
    "Responda com UMA palavra: positivo, negativo ou neutro.\n\nManchete: "
)

client = anthropic.Anthropic()

pedidos = [
    Request(
        custom_id=f"manchete-{i}",
        params=MessageCreateParamsNonStreaming(
            model="claude-haiku-5-5",
            max_tokens=1024,
            messages=[{"role": "user", "content": PROMPT + texto}],
        ),
    )
    for i, texto in enumerate(MANCHETES)
]

lote = client.messages.batches.create(requests=pedidos)
print("lote criado:", lote.id)
print("status:", lote.processing_status)

with open("lote_id.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(lote.id)
