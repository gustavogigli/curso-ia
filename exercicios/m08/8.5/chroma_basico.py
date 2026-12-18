# Capítulo 8.5: Chroma, o banco vetorial local
# Precisa de embedding_falso.py (capítulo 8.3) na mesma pasta.
# Rode com: python chroma_basico.py
import chromadb

from embedding_falso import embed_falso

DOCS = [
    "O Copom elevou a taxa Selic para conter a inflação.",
    "A inflação de serviços segue pressionada pelo mercado de trabalho.",
    "O time venceu a final do campeonato.",
    "A taxa Selic é a taxa básica de juros da economia.",
]
IDS = ["d0", "d1", "d2", "d3"]
FONTES = ["ata 270", "ata 270", "esporte", "glossário"]

# PersistentClient guarda tudo na pasta "chroma_db" (sobrevive ao fechar o programa)
client = chromadb.PersistentClient(path="chroma_db")

# "cosine" diz ao Chroma para medir a distância como 1 - cosseno
colecao = client.get_or_create_collection(
    name="teste", configuration={"hnsw": {"space": "cosine"}}
)

# upsert: insere, ou atualiza se o id já existe (pode rodar o script de novo)
colecao.upsert(
    ids=IDS,
    documents=DOCS,
    embeddings=embed_falso(DOCS).tolist(),
    metadatas=[{"fonte": f} for f in FONTES],
)
print("documentos na coleção:", colecao.count())

pergunta = "Por que o Copom subiu os juros?"
res = colecao.query(
    query_embeddings=embed_falso([pergunta]).tolist(),
    n_results=2,
)
print("\npergunta:", pergunta)
for doc, dist, meta in zip(
    res["documents"][0], res["distances"][0], res["metadatas"][0]
):
    print(f"  distância {dist:.3f} | similaridade {1 - dist:.3f} | {meta['fonte']} | {doc}")

# filtro por metadado: só documentos da ata 270
res2 = colecao.query(
    query_embeddings=embed_falso([pergunta]).tolist(),
    n_results=2,
    where={"fonte": "ata 270"},
)
print("\ncom filtro fonte = 'ata 270':")
for doc in res2["documents"][0]:
    print("  ", doc)
