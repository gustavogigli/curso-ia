# Capítulo 8.7: reranking grátis com um cross-encoder aberto (roda no seu PC)
# Precisa: pip install sentence-transformers  (baixa o modelo na primeira vez)
# Rode com: python cross_encoder.py
from sentence_transformers import CrossEncoder

from reranking import CANDIDATOS, PERGUNTA

modelo = CrossEncoder("BAAI/bge-reranker-v2-m3")

pares = [(PERGUNTA, trecho) for trecho in CANDIDATOS]
notas = modelo.predict(pares)  # uma nota por par (pergunta, trecho)

ordem = sorted(range(len(CANDIDATOS)), key=lambda i: notas[i], reverse=True)
for i in ordem:
    print(f"{notas[i]:8.3f}  {CANDIDATOS[i]}")
