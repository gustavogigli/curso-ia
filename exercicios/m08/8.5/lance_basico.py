# Capítulo 8.5: LanceDB, banco vetorial embutido que guarda tudo em arquivos
# Precisa: pip install lancedb ; e embedding_falso.py (capítulo 8.3) na mesma pasta
import lancedb

from embedding_falso import embed_falso

DOCS = [
    "O Copom elevou a taxa Selic para conter a inflação.",
    "A inflação de serviços segue pressionada pelo mercado de trabalho.",
    "O time venceu a final do campeonato.",
    "A taxa Selic é a taxa básica de juros da economia.",
]
vetores = embed_falso(DOCS)
linhas = [
    {"id": f"d{i}", "texto": t, "vector": v.tolist()} for i, (t, v) in enumerate(zip(DOCS, vetores))
]

db = lancedb.connect("lance_db")  # uma pasta com os arquivos do banco
tabela = db.create_table("teste", data=linhas, mode="overwrite")

consulta = embed_falso(["Por que o Copom subiu os juros?"])[0]
achados = tabela.search(consulta.tolist()).metric("cosine").limit(2).to_list()
for a in achados:
    print(f"distância {a['_distance']:.3f} | {a['texto']}")
