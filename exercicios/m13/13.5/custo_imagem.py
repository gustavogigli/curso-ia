"""13.5: estima os tokens e o custo de imagens (e paginas de PDF) para o Claude Haiku 5.5.
Formula da documentacao: tokens = ceil(largura/28) * ceil(altura/28), com limite de 2.576 px no lado
maior e 4.784 tokens (modelos 4.7 em diante). Rode: python custo_imagem.py [imagem.png ...]
Precisa de Pillow (pip install pillow)."""
import math
import sys

PRECO_ENTRADA = 0.10      # US$ por MTok (Haiku 5.5, prompts ate 100 mil tokens)
LADO_MAX = 2576
TOKENS_MAX = 4784


def tokens_imagem(largura: int, altura: int) -> int:
    """Estimativa. A API redimensiona imagens grandes; aqui imitamos de forma aproximada."""
    fator = min(1.0, LADO_MAX / max(largura, altura))
    largura, altura = largura * fator, altura * fator
    tokens = math.ceil(largura / 28) * math.ceil(altura / 28)
    while tokens > TOKENS_MAX:        # reduz 1% por vez ate caber no limite
        largura, altura = largura * 0.99, altura * 0.99
        tokens = math.ceil(largura / 28) * math.ceil(altura / 28)
    return tokens


def custo(tokens: int) -> float:
    return tokens * PRECO_ENTRADA / 1_000_000


if __name__ == "__main__":
    exemplos = [(1000, 1000), (1920, 1080), (4000, 3000), (800, 600), (200, 200)]
    print("largura x altura -> tokens, custo por imagem, custo de 1.000 imagens")
    for w, h in exemplos:
        t = tokens_imagem(w, h)
        print(f"{w:5d} x {h:<5d} -> {t:5d} tokens, US$ {custo(t):.6f}, US$ {custo(t) * 1000:.3f} por mil")
    if len(sys.argv) > 1:
        from PIL import Image
        for caminho in sys.argv[1:]:
            with Image.open(caminho) as im:
                t = tokens_imagem(*im.size)
            print(f"{caminho}: {im.size[0]}x{im.size[1]} -> {t} tokens, US$ {custo(t):.6f}")
