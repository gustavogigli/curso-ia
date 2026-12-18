# Capítulo 8.11: responde perguntas sobre as atas com busca híbrida + Haiku 5.5
# Uso: python perguntar.py falso "O que o Comitê decidiu sobre a Selic?"
#      python perguntar.py local "..." --api       (chama o Haiku 5.5; precisa de chave)
import sys

from rag_lib import abrir_colecao, busca_hibrida

PRECO_ENTRADA, PRECO_SAIDA = 0.10, 0.50  # Haiku 5.5, US$ por milhão de tokens
K = 5

SISTEMA = (
    "Você responde perguntas sobre atas do Copom do Banco Central do Brasil. "
    "Use somente os trechos fornecidos. Cite a fonte de cada afirmação no formato "
    "[ata N, parágrafo P]. Se os trechos não bastarem, diga que não encontrou."
)

backend, pergunta = sys.argv[1], sys.argv[2]
colecao = abrir_colecao(backend)
ids = busca_hibrida(colecao, pergunta, backend)[:K]
achados = colecao.get(ids=ids)
por_id = dict(zip(achados["ids"], zip(achados["documents"], achados["metadatas"])))

blocos = []
for i in ids:
    texto, meta = por_id[i]
    blocos.append(f'<trecho fonte="ata {meta["ata"]}, parágrafo {meta["paragrafo"]}">{texto}</trecho>')
prompt = "\n".join(blocos) + f"\n\nPergunta: {pergunta}"
print(prompt)
est = (len(SISTEMA) + len(prompt)) // 4
print(f"\n~{est} tokens de entrada; custo estimado com 300 de saída: "
      f"US$ {(est * PRECO_ENTRADA + 300 * PRECO_SAIDA) / 1_000_000:.6f}")

if "--api" in sys.argv:
    import anthropic

    r = anthropic.Anthropic().messages.create(
        model="claude-haiku-5-5",
        max_tokens=2048,
        system=SISTEMA,
        messages=[{"role": "user", "content": prompt}],
    )
    print("\n" + "".join(b.text for b in r.content if b.type == "text"))
    u = r.usage
    custo = (u.input_tokens * PRECO_ENTRADA + u.output_tokens * PRECO_SAIDA) / 1_000_000
    print(f"\ncusto real: US$ {custo:.6f}")
