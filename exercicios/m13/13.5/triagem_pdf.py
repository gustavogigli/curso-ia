"""13.5: antes de pagar visao, olhe o PDF: tem camada de texto? quantas paginas? quanto custaria?
Uso: python triagem_pdf.py release.pdf [pagina_inicial pagina_final]   (paginas contam a partir de 1)
Se informar o intervalo, grava release_recorte.pdf so com essas paginas. Precisa de pymupdf."""
import sys

import pymupdf

PRECO_ENTRADA = 0.10       # US$ por MTok, Haiku 5.5 ate 100 mil tokens por prompt
PRECO_ENTRADA_LONGO = 0.50  # acima de 100 mil tokens


def custo(tokens):
    preco = PRECO_ENTRADA if tokens <= 100_000 else PRECO_ENTRADA_LONGO
    return tokens * preco / 1_000_000


def main():
    caminho = sys.argv[1]
    doc = pymupdf.open(caminho)
    com_texto = sum(1 for p in doc if len(p.get_text().strip()) > 50)
    print(f"{len(doc)} paginas, {com_texto} com camada de texto")
    chars = sum(len(p.get_text()) for p in doc)
    tokens_texto = chars / 3.5                   # ~3,5 caracteres por token em portugues (estimativa)
    print(f"so texto extraido: ~{tokens_texto:,.0f} tokens, US$ {custo(tokens_texto):.4f}")
    # PDF enviado a API: ~1.500 a 3.000 tokens de texto + ate 1.568 tokens de imagem por pagina
    for rotulo, por_pagina in (("API, estimativa baixa", 1500 + 1568), ("API, estimativa alta", 3000 + 1568)):
        t = por_pagina * len(doc)
        print(f"{rotulo}: ~{t:,} tokens, US$ {custo(t):.4f}")
    if len(sys.argv) >= 4:
        ini, fim = int(sys.argv[2]), int(sys.argv[3])
        doc.select(list(range(ini - 1, fim)))
        saida = caminho.rsplit(".", 1)[0] + "_recorte.pdf"
        doc.save(saida)
        print(f"recorte das paginas {ini} a {fim} gravado em {saida}")


if __name__ == "__main__":
    main()
