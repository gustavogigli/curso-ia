# Capítulo 8.11: peças comuns do RAG das atas do Copom
# Precisa de embedding_falso.py (8.3) e busca_hibrida.py (8.6) na mesma pasta.
import re
from pathlib import Path

import chromadb

from busca_hibrida import bm25, ranking, rrf
from embedding_falso import embed_falso

MODELO_LOCAL = "intfloat/multilingual-e5-small"
MODELO_VOYAGE = "voyage-4-lite"
_cache_modelo = {}


def embed(textos, tipo, backend):
    # tipo: "document" (trechos) ou "query" (pergunta). backend: falso, local ou voyage
    # (um sufixo como "_ctx" é só o nome da coleção: "falso_ctx" usa o embedding "falso")
    backend = backend.split("_")[0]
    if backend == "falso":
        return embed_falso(textos).tolist()
    if backend == "local":
        from sentence_transformers import SentenceTransformer

        if "m" not in _cache_modelo:
            _cache_modelo["m"] = SentenceTransformer(MODELO_LOCAL)
        prefixo = "passage: " if tipo == "document" else "query: "  # exigência do e5
        vetores = _cache_modelo["m"].encode(
            [prefixo + t for t in textos], normalize_embeddings=True
        )
        return vetores.tolist()
    if backend == "voyage":
        import voyageai

        vo = voyageai.Client()  # lê VOYAGE_API_KEY
        return vo.embed(textos, model=MODELO_VOYAGE, input_type=tipo).embeddings
    raise ValueError(f"backend desconhecido: {backend}")


def quebrar_longo(texto, maximo=1200):
    # divide blocos muito longos em sentenças, sem passar de `maximo` caracteres
    if len(texto) <= maximo:
        return [texto]
    partes, atual = [], ""
    for s in re.split(r"(?<=[.!?])\s+", texto):
        if atual and len(atual) + len(s) + 1 > maximo:
            partes.append(atual)
            atual = s
        else:
            atual = f"{atual} {s}".strip()
    return partes + [atual] if atual else partes


def chunks_da_ata(caminho):
    # um chunk por parágrafo numerado; guarda seção e número do parágrafo
    numero = re.search(r"ata_(\d+)", caminho.name).group(1)
    blocos = caminho.read_text(encoding="utf-8").split("\n\n")
    titulo, secao, saida = blocos[0].strip(), "", []
    for bloco in blocos[1:]:
        bloco = bloco.strip()
        if re.match(r"^[A-D]\)\s", bloco):
            secao = bloco
            continue
        if len(bloco) < 40:
            continue
        m = re.match(r"^(\d+)\.\s", bloco)
        paragrafo = m.group(1) if m else "-"
        for j, parte in enumerate(quebrar_longo(bloco)):
            sufixo = "" if j == 0 else f"-{j + 1}"
            ident = f"ata{numero}-p{paragrafo}{sufixo}" if m else f"ata{numero}-x{len(saida)}"
            saida.append(
                {
                    "id": ident,
                    "texto": parte,
                    "meta": {"ata": numero, "secao": secao, "paragrafo": paragrafo, "titulo": titulo},
                }
            )
    return saida


def abrir_colecao(backend):
    client = chromadb.PersistentClient(path="chroma_db")
    return client.get_or_create_collection(
        name=f"atas_{backend}", configuration={"hnsw": {"space": "cosine"}}
    )


def busca_vetorial(colecao, pergunta, backend, n=20):
    res = colecao.query(query_embeddings=embed([pergunta], "query", backend), n_results=n)
    return res["ids"][0]


def busca_bm25(colecao, pergunta, n=20):
    todos = colecao.get()  # todos os chunks (ids e textos)
    pontos = bm25(pergunta, todos["documents"])
    return [todos["ids"][i] for i in ranking(pontos)[:n] if pontos[i] > 0]


def busca_hibrida(colecao, pergunta, backend, n=20):
    fusao = rrf([busca_vetorial(colecao, pergunta, backend, n), busca_bm25(colecao, pergunta, n)])
    return [ident for ident, _ in fusao]
