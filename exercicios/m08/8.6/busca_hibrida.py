# Capítulo 8.6: BM25 feito à mão e Reciprocal Rank Fusion (RRF)
# Precisa de embedding_falso.py (capítulo 8.3) na mesma pasta.
# Rode com: python busca_hibrida.py
import math

import numpy as np

from embedding_falso import embed_falso, palavras

DOCS = [
    "A Selic foi mantida em 15,00% ao ano.",
    "A inflação de serviços segue pressionada.",
    "O Comitê avalia que o balanço de riscos exige cautela.",
    "Os preços de alimentos e a inflação de bens industriais desaceleraram.",
    "O IPCA acumulado em 12 meses ficou acima do teto da meta.",
    "A taxa básica de juros permanece restritiva por período prolongado.",
]


def bm25(pergunta, docs, k1=1.5, b=0.75):
    # devolve uma pontuação BM25 por documento
    corpus = [palavras(d) for d in docs]
    n = len(corpus)
    comprimento_medio = sum(len(d) for d in corpus) / n
    pontos = []
    for doc in corpus:
        total = 0.0
        for termo in set(palavras(pergunta)):
            n_t = sum(1 for d in corpus if termo in d)  # em quantos docs aparece
            if n_t == 0:
                continue
            idf = math.log((n - n_t + 0.5) / (n_t + 0.5) + 1)
            f = doc.count(termo)  # quantas vezes aparece neste doc
            total += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * len(doc) / comprimento_medio))
        pontos.append(total)
    return pontos


def ranking(pontos):
    # índices dos documentos, do melhor para o pior
    return sorted(range(len(pontos)), key=lambda i: pontos[i], reverse=True)


def rrf(rankings, k=60):
    # score(d) = soma, sobre cada ranking, de 1 / (k + posição), posição começando em 1
    score = {}
    for r in rankings:
        for posicao, doc in enumerate(r, start=1):
            score[doc] = score.get(doc, 0.0) + 1.0 / (k + posicao)
    return sorted(score.items(), key=lambda par: par[1], reverse=True)


if __name__ == "__main__":
    pergunta = "Selic 15%"
    pontos_bm25 = bm25(pergunta, DOCS)
    r_bm25 = ranking(pontos_bm25)

    sim = embed_falso(DOCS) @ embed_falso([pergunta])[0]
    r_vet = ranking(list(sim))

    print("pergunta:", pergunta)
    print("BM25:   ", [(i, round(pontos_bm25[i], 3)) for i in r_bm25[:3]])
    print("vetores:", [(i, round(float(sim[i]), 3)) for i in r_vet[:3]])
    fusao = rrf([r_bm25, r_vet])
    print("RRF:    ", [(i, round(s, 4)) for i, s in fusao[:3]])

    # conferência com a biblioteca rank-bm25 (opcional: pip install rank-bm25)
    try:
        from rank_bm25 import BM25Okapi

        lib = BM25Okapi([palavras(d) for d in DOCS], k1=1.5, b=0.75)
        print("rank-bm25:", np.round(lib.get_scores(palavras(pergunta)), 3))
        print("à mão:    ", np.round(pontos_bm25, 3))
    except ImportError:
        print("(rank-bm25 não instalado; pulei a conferência)")
