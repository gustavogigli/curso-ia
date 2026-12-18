# Capítulo 8.11: lê atas/ata_*.txt, corta em chunks e grava no Chroma
# Uso: python indexar.py falso      (de graça, sem baixar modelo)
#      python indexar.py falso --contexto   (Contextual Retrieval com o Haiku 5.5; precisa de contexto.py do 8.8)
#      python indexar.py local      (modelo aberto grátis, baixa ~470 MB na 1ª vez)
#      python indexar.py voyage     (API paga da Voyage AI)
import json
import sys
from pathlib import Path

from rag_lib import abrir_colecao, chunks_da_ata, embed

backend = sys.argv[1] if len(sys.argv) > 1 else "falso"
usar_contexto = "--contexto" in sys.argv
chunks = []
custo_total = 0.0
for caminho in sorted(Path("atas").glob("ata_*.txt")):
    achados = chunks_da_ata(caminho)
    print(f"{caminho.name}: {len(achados)} chunks")
    if usar_contexto:
        import anthropic

        from contexto import contextualizar

        client = anthropic.Anthropic()
        documento = caminho.read_text(encoding="utf-8")
        arquivo = Path("contextos.json")  # guarda o que já foi pago: rodar de novo não cobra de novo
        guardados = json.loads(arquivo.read_text(encoding="utf-8")) if arquivo.exists() else {}
        for c in achados:
            if c["id"] not in guardados:
                guardados[c["id"]], custo = contextualizar(client, documento, c["texto"])
                custo_total += custo
            c["texto"] = guardados[c["id"]] + "\n\n" + c["texto"]
        arquivo.write_text(json.dumps(guardados, ensure_ascii=False, indent=1), encoding="utf-8")
    chunks.extend(achados)

nome = backend + ("_ctx" if usar_contexto else "")
colecao = abrir_colecao(nome)
textos = [c["texto"] for c in chunks]
LOTE = 64
for i in range(0, len(chunks), LOTE):
    parte = chunks[i : i + LOTE]
    colecao.upsert(
        ids=[c["id"] for c in parte],
        documents=[c["texto"] for c in parte],
        embeddings=embed([c["texto"] for c in parte], "document", backend),
        metadatas=[c["meta"] for c in parte],
    )
tokens = sum(len(t) for t in textos) // 4
print(f"\n{colecao.count()} chunks na coleção atas_{nome} (~{tokens} tokens de texto)")
if usar_contexto:
    print(f"custo dos contextos nesta execução: US$ {custo_total:.4f}")
