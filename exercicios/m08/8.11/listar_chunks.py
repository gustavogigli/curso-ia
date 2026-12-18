# Capítulo 8.11: lista os ids e o começo de cada chunk, para você montar o gabarito
# Uso: python listar_chunks.py falso            (ou local, voyage, falso_ctx...)
#      python listar_chunks.py falso 283        (só a ata 283)
import sys

from rag_lib import abrir_colecao

backend = sys.argv[1] if len(sys.argv) > 1 else "falso"
ata = sys.argv[2] if len(sys.argv) > 2 else None
colecao = abrir_colecao(backend)
dados = colecao.get(where={"ata": ata}) if ata else colecao.get()
for ident, texto in sorted(zip(dados["ids"], dados["documents"])):
    print(f"{ident:16} {texto[:90]!r}")
print(f"\n{len(dados['ids'])} chunks")
