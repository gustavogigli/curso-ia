# Capítulo 8.8: Contextual Retrieval: gerar o contexto de cada chunk com Haiku 5.5
# Rode a parte local (sem chave) com: python contexto.py
# Rode com a API de verdade com:      python contexto.py --api [caminho_da_ata.txt]
import sys

MODELO = "claude-haiku-5-5"
# US$ por milhão de tokens, Haiku 5.5, prompts até 100 mil tokens
PRECO_ENTRADA = 0.10
PRECO_ESCRITA_CACHE = PRECO_ENTRADA * 1.25  # 1ª leitura do documento (cache de 5 min)
PRECO_LEITURA_CACHE = PRECO_ENTRADA * 0.10  # leituras seguintes
PRECO_SAIDA = 0.50

INSTRUCAO = (
    "Aqui está o trecho que queremos situar dentro do documento inteiro:\n"
    "<chunk>\n{chunk}\n</chunk>\n"
    "Escreva um contexto curto (uma ou duas frases) que situe este trecho no "
    "documento, para melhorar a busca. Inclua o nome do documento, a data e o "
    "assunto, se estiverem claros. Responda somente com o contexto, nada mais."
)


def montar_mensagens(documento, chunk):
    # o documento vai num bloco com cache_control: igual em todas as chamadas
    # do mesmo documento, então da 2ª chamada em diante ele é lido do cache
    return [
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": f"<document>\n{documento}\n</document>",
                    "cache_control": {"type": "ephemeral"},
                },
                {"type": "text", "text": INSTRUCAO.format(chunk=chunk)},
            ],
        }
    ]


def custo_documento(tokens_doc, n_chunks, tokens_chunk=300, tokens_saida=60):
    # 1 escrita de cache + (n-1) leituras; a instrução e o chunk não entram no cache
    novos = n_chunks * (tokens_chunk + 80)  # 80 tokens de instrução fixa
    escrita = tokens_doc * PRECO_ESCRITA_CACHE
    leitura = (n_chunks - 1) * tokens_doc * PRECO_LEITURA_CACHE
    entrada = novos * PRECO_ENTRADA
    saida = n_chunks * tokens_saida * PRECO_SAIDA
    return (escrita + leitura + entrada + saida) / 1_000_000


def custo_sem_cache(tokens_doc, n_chunks, tokens_chunk=300, tokens_saida=60):
    entrada = n_chunks * (tokens_doc + tokens_chunk + 80) * PRECO_ENTRADA
    saida = n_chunks * tokens_saida * PRECO_SAIDA
    return (entrada + saida) / 1_000_000


def custo_resposta(u):
    # u = resposta.usage; input_tokens NÃO inclui os tokens de cache
    escrita = getattr(u, "cache_creation_input_tokens", 0) or 0
    leitura = getattr(u, "cache_read_input_tokens", 0) or 0
    return (
        u.input_tokens * PRECO_ENTRADA
        + escrita * PRECO_ESCRITA_CACHE
        + leitura * PRECO_LEITURA_CACHE
        + u.output_tokens * PRECO_SAIDA
    ) / 1_000_000


def contextualizar(client, documento, chunk):
    # devolve (contexto, custo em US$) para um chunk; o documento inteiro vai no cache
    r = client.messages.create(
        model=MODELO,
        max_tokens=300,
        thinking={"type": "disabled"},  # tarefa simples: sem raciocínio, sem custo extra
        messages=montar_mensagens(documento, chunk),
    )
    texto = "".join(b.text for b in r.content if b.type == "text").strip()
    return texto, custo_resposta(r.usage)


if __name__ == "__main__":
    if len(sys.argv) > 2:  # opcional: caminho de uma ata, ex.: atas\ata_283.txt
        documento = open(sys.argv[2], encoding="utf-8").read()
    else:  # texto de teste com mais de 512 tokens (mínimo para o cache no Haiku 5.5)
        documento = "Ata de teste do Copom, parágrafo repetido para ocupar espaço. " * 80
    chunk = "O Comitê decidiu manter a taxa Selic em 15,00% a.a."
    print(montar_mensagens(documento, chunk)[0]["content"][1]["text"])

    # ata de ~10.000 tokens cortada em ~33 chunks de ~300 tokens
    com = custo_documento(10000, 33)
    sem = custo_sem_cache(10000, 33)
    print(f"\n1 ata, com cache: US$ {com:.4f} | sem cache: US$ {sem:.4f}")
    print(f"8 atas, com cache: US$ {8 * com:.3f} | sem cache: US$ {8 * sem:.3f}")

    # as premissas do artigo da Anthropic: docs de 8 mil tokens, chunks de 800, 100 de saída
    por_doc = custo_documento(8000, 10, tokens_chunk=770, tokens_saida=100)
    print(f"premissas do artigo, Haiku 5.5: US$ {por_doc / 8000 * 1_000_000:.2f} por milhão de tokens de documento")

    if "--api" in sys.argv:
        import anthropic

        client = anthropic.Anthropic()
        for _ in range(2):  # 2 chamadas: a 2ª deve ler o cache
            r = client.messages.create(
                model=MODELO,
                max_tokens=300,
                thinking={"type": "disabled"},  # tarefa simples: sem raciocínio, sem custo extra
                messages=montar_mensagens(documento, chunk),
            )
            u = r.usage
            print(
                f"entrada {u.input_tokens} | escrita cache {u.cache_creation_input_tokens} "
                f"| leitura cache {u.cache_read_input_tokens} | saída {u.output_tokens} "
                f"| US$ {custo_resposta(u):.6f}"
            )
