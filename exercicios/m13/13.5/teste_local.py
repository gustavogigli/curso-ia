"""Testa a parte local: cria uma imagem de tabela e um PDF de 2 paginas, monta os blocos."""
from PIL import Image, ImageDraw
import fitz  # pymupdf

import custo_imagem as ci
import ler_documento as ld

img = Image.new("RGB", (1000, 600), "white")
d = ImageDraw.Draw(img)
d.text((20, 20), "Trimestre  Receita (R$ mi)  Lucro (R$ mi)", fill="black")
d.text((20, 60), "1T26       1.200            210", fill="black")
d.text((20, 100), "2T26       1.350            260", fill="black")
img.save("tabela.png")
print("tokens tabela.png:", ci.tokens_imagem(*img.size))

doc = fitz.open()
for i in range(2):
    p = doc.new_page()
    p.insert_text((72, 72), f"Release de resultados, pagina {i + 1}. Receita liquida cresceu 12%.")
doc.save("release.pdf")
print("paginas do pdf:", len(doc))

for arq in ("tabela.png", "release.pdf"):
    blocos = ld.montar_conteudo(arq, "Extraia os dados.")
    print(arq, "->", blocos[0]["type"], blocos[0]["source"]["media_type"], blocos[1]["type"])
