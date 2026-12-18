"""13.8: self-consistency (votacao) em simulacao: quanto a acuracia sobe ao amostrar N respostas?
Cada resposta individual acerta com probabilidade p; a votacao pega a mais frequente.
Rode: python votacao.py"""
import random
from collections import Counter

random.seed(1)


def uma_resposta(p_certa, n_erradas=4):
    """Acerta com prob. p_certa; senao escolhe uma entre n_erradas respostas erradas (espalhadas)."""
    return "certa" if random.random() < p_certa else f"errada{random.randrange(n_erradas)}"


def acuracia_votacao(p_certa, n_amostras, tentativas=20000):
    acertos = 0
    for _ in range(tentativas):
        votos = Counter(uma_resposta(p_certa) for _ in range(n_amostras))
        mais_votada = votos.most_common(1)[0][0]
        acertos += mais_votada == "certa"
    return acertos / tentativas


def passa_em_k(p, k):
    """pass@k: chance de pelo menos uma entre k tentativas estar certa = 1 - (1-p)^k"""
    return 1 - (1 - p) ** k


for p in (0.4, 0.6):
    print(f"\nacerto individual p = {p}")
    for n in (1, 5, 15, 40):
        print(f"  votacao com N = {n:2d}: {acuracia_votacao(p, n):.3f} | custo = {n}x tokens de saida")
    print(f"  pass@5 (se houver um verificador perfeito): {passa_em_k(p, 5):.3f}")

# Custo: Haiku 5.5, saida US$ 0,50/MTok, 800 tokens de raciocinio+resposta por amostra, 1.000 perguntas
for n in (1, 5, 15, 40):
    print(f"N={n:2d}: US$ {1000 * n * 800 * 0.50 / 1_000_000:.2f} por 1.000 perguntas (so saida)")
