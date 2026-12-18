# Capítulo 8.10: recall@k, MRR e prompt do juiz (fidelidade e relevância)
# Rode com: python metricas.py


def recall_em_k(recuperados, relevantes, k):
    # fração dos trechos relevantes que aparecem entre os k primeiros
    topo = set(recuperados[:k])
    return len(topo & set(relevantes)) / len(relevantes)


def acerto_em_k(recuperados, relevantes, k):
    # 1 se ao menos um relevante está no topo k, senão 0 ("hit rate")
    return 1.0 if set(recuperados[:k]) & set(relevantes) else 0.0


def rr(recuperados, relevantes):
    # inverso da posição do primeiro relevante (posição começa em 1)
    for posicao, trecho in enumerate(recuperados, start=1):
        if trecho in relevantes:
            return 1.0 / posicao
    return 0.0


def media(valores):
    return sum(valores) / len(valores)


PROMPT_JUIZ = """Você avalia um sistema de perguntas e respostas.

<pergunta>{pergunta}</pergunta>
<trechos>{trechos}</trechos>
<resposta>{resposta}</resposta>

Dê duas notas, de 0 a 1:
- fidelidade: fração das afirmações da resposta que estão sustentadas pelos trechos.
- relevancia: o quanto a resposta atende à pergunta.
Responda somente com JSON: {{"fidelidade": 0.0, "relevancia": 0.0, "motivo": "uma frase"}}"""


def fidelidade(afirmacoes_sustentadas, afirmacoes_total):
    return afirmacoes_sustentadas / afirmacoes_total


if __name__ == "__main__":
    # 4 perguntas; para cada uma: o que a busca devolveu (ids, em ordem) e o gabarito
    casos = [
        (["c7", "c2", "c9", "c1", "c4"], ["c2"]),
        (["c3", "c8", "c5", "c6", "c1"], ["c5", "c1"]),
        (["c4", "c9", "c7", "c2", "c6"], ["c8"]),
        (["c1", "c6", "c2", "c3", "c9"], ["c1"]),
    ]
    for k in (1, 3, 5):
        r = media([recall_em_k(rec, rel, k) for rec, rel in casos])
        h = media([acerto_em_k(rec, rel, k) for rec, rel in casos])
        print(f"k={k}: recall@k = {r:.3f} | acerto@k = {h:.3f}")
    rrs = [rr(rec, rel) for rec, rel in casos]
    print("RR por pergunta:", [round(x, 3) for x in rrs])
    print(f"MRR = {media(rrs):.3f}")
    print(f"fidelidade 3 de 4 afirmações = {fidelidade(3, 4):.2f}")
