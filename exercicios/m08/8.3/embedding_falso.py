# Capítulo 8.3: um "embedding de brinquedo" para testar sem baixar modelo
# Ele NÃO entende significado: só conta palavras (truque do hashing).
# Serve para testar o encanamento do RAG (chunking, banco, busca) de graça.
import hashlib
import re
import unicodedata

import numpy as np

DIMENSOES = 256


def normalizar(texto):
    # minúsculas e sem acentos: "Inflação" vira "inflacao"
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c))


def palavras(texto):
    return re.findall(r"[a-z0-9]+", normalizar(texto))


def embed_falso(textos):
    vetores = np.zeros((len(textos), DIMENSOES))
    for i, texto in enumerate(textos):
        for palavra in palavras(texto):
            h = int(hashlib.md5(palavra.encode("utf-8")).hexdigest(), 16)
            vetores[i, h % DIMENSOES] += 1.0
    normas = np.linalg.norm(vetores, axis=1, keepdims=True)
    normas[normas == 0] = 1.0
    return vetores / normas


if __name__ == "__main__":
    textos = [
        "O Copom elevou a taxa Selic para conter a inflação.",
        "A inflação levou o Copom a subir a Selic.",
        "O time venceu a final do campeonato.",
    ]
    v = embed_falso(textos)
    print("formato:", v.shape)
    print("cosseno 0x1:", round(float(v[0] @ v[1]), 4))
    print("cosseno 0x2:", round(float(v[0] @ v[2]), 4))
