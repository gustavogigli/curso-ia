"""6.8: descreve um gráfico em imagem (PNG, JPG, GIF ou WEBP).

Uso:  python ler_imagem.py grafico.png
"""
import base64
import sys

import anthropic

PRECO_ENTRADA = 0.10
PRECO_SAIDA = 0.50

if len(sys.argv) != 2:
    raise SystemExit("Uso: python ler_imagem.py imagem.png")

caminho = sys.argv[1]
tipos = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
         ".gif": "image/gif", ".webp": "image/webp"}
extensao = caminho[caminho.rfind("."):].lower()
if extensao not in tipos:
    raise SystemExit("Formato não suportado. Use png, jpg, gif ou webp.")

with open(caminho, "rb") as arquivo:
    imagem_base64 = base64.standard_b64encode(arquivo.read()).decode("utf-8")

client = anthropic.Anthropic()
resposta = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=2048,
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "image",
                 "source": {"type": "base64", "media_type": tipos[extensao], "data": imagem_base64}},
                {"type": "text",
                 "text": "Descreva este gráfico: título, eixos, tendência e os valores "
                         "mais importantes que você consegue ler. Não invente o que não enxergar."},
            ],
        }
    ],
)

for bloco in resposta.content:
    if bloco.type == "text":
        print(bloco.text)

uso = resposta.usage
custo = (uso.input_tokens * PRECO_ENTRADA + uso.output_tokens * PRECO_SAIDA) / 1_000_000
print(f"\ntokens: entrada {uso.input_tokens}, saída {uso.output_tokens}; custo US$ {custo:.6f}")
