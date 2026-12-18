# Capítulo 8.11: mede recall@k e MRR de três buscas (vetores, BM25, híbrida), sem API
# Uso: python avaliar.py falso
import json
import sys
from pathlib import Path

from rag_lib import abrir_colecao, busca_bm25, busca_hibrida, busca_vetorial

backend = sys.argv[1] if len(sys.argv) > 1 else "falso"
casos = json.loads(Path("perguntas.json").read_text(encoding="utf-8"))
colecao = abrir_colecao(backend)

buscas = {
    "vetores": lambda p: busca_vetorial(colecao, p, backend),
    "bm25": lambda p: busca_bm25(colecao, p),
    "híbrida": lambda p: busca_hibrida(colecao, p, backend),
}
K = 5
print(f"{'busca':10} {'recall@5':>9} {'MRR':>7}")
for nome, buscar in buscas.items():
    recalls, rrs = [], []
    for caso in casos:
        achados = buscar(caso["pergunta"])
        rel = set(caso["relevantes"])
        recalls.append(len(set(achados[:K]) & rel) / len(rel))
        pos = next((i for i, a in enumerate(achados, start=1) if a in rel), None)
        rrs.append(1 / pos if pos else 0.0)
    print(f"{nome:10} {sum(recalls) / len(recalls):9.3f} {sum(rrs) / len(rrs):7.3f}")
