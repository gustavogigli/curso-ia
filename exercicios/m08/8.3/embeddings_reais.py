# Capítulo 8.3: embeddings de verdade, aberto (grátis) ou pago
# Uso: python embeddings_reais.py local    (modelo aberto; baixa ~470 MB na 1ª vez)
#      python embeddings_reais.py voyage   (API da Voyage AI; precisa de VOYAGE_API_KEY)
import sys

import numpy as np

FRASES = [
    "O Copom elevou a taxa Selic para conter a inflação.",
    "O Banco Central subiu os juros básicos para esfriar os preços.",
    "O time paulista venceu a final do campeonato.",
]
PERGUNTA = "Por que o Banco Central aumentou a taxa de juros?"


def embed_local(textos, tipo):
    from sentence_transformers import SentenceTransformer

    modelo = SentenceTransformer("intfloat/multilingual-e5-small")
    prefixo = "passage: " if tipo == "document" else "query: "  # o e5 exige o prefixo
    return modelo.encode([prefixo + t for t in textos], normalize_embeddings=True)


def embed_voyage(textos, tipo):
    import voyageai

    vo = voyageai.Client()  # lê VOYAGE_API_KEY do ambiente
    resultado = vo.embed(textos, model="voyage-4-lite", input_type=tipo)
    print("tokens cobrados:", resultado.total_tokens)
    return np.array(resultado.embeddings)


if __name__ == "__main__":
    embed = embed_voyage if sys.argv[1] == "voyage" else embed_local
    docs = embed(FRASES, "document")
    consulta = embed([PERGUNTA], "query")[0]
    print("formato dos documentos:", docs.shape)
    # cosseno = produto interno / (normas); normas calculadas para não depender da normalização
    sims = docs @ consulta / (np.linalg.norm(docs, axis=1) * np.linalg.norm(consulta))
    for frase, s in zip(FRASES, sims):
        print(f"{s:.3f}  {frase}")
