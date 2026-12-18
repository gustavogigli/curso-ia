# estatistica_evals.py: estatística de um eval (capítulo 9.1)
# Lê um CSV com o acerto (1) ou erro (0) de dois modelos nas MESMAS perguntas
# e imprime taxa de acerto, intervalo de confiança, teste de McNemar e tamanho de amostra.
# Não chama API nenhuma: custo zero.
import csv
import math
import sys
from statistics import NormalDist

Z95 = NormalDist().inv_cdf(0.975)  # 1,95996...: o "1,96" do intervalo de 95%


def erro_padrao(p, n):
    return math.sqrt(p * (1 - p) / n)


def ic_wald(acertos, n, z=Z95):
    p = acertos / n
    margem = z * erro_padrao(p, n)
    return p - margem, p + margem


def ic_wilson(acertos, n, z=Z95):
    p = acertos / n
    centro = (p + z**2 / (2 * n)) / (1 + z**2 / n)
    meia = (z / (1 + z**2 / n)) * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2))
    return centro - meia, centro + meia


def mcnemar(b, c):
    # b: A acerta e B erra; c: A erra e B acerta
    qui2 = (b - c) ** 2 / (b + c)
    p_qui2 = math.erfc(math.sqrt(qui2 / 2))  # qui-quadrado com 1 grau de liberdade
    n = b + c
    k = max(b, c)
    cauda = sum(math.comb(n, i) for i in range(k, n + 1)) / 2**n
    p_exato = min(1.0, 2 * cauda)
    return qui2, p_qui2, p_exato


def tamanho_amostra(p, margem, z=Z95):
    return math.ceil(z**2 * p * (1 - p) / margem**2)


def tamanho_amostra_pareado(delta, p_disc, alfa=0.05, poder=0.80):
    z_a = NormalDist().inv_cdf(1 - alfa / 2)
    z_b = NormalDist().inv_cdf(poder)
    raiz = z_a * math.sqrt(p_disc) + z_b * math.sqrt(p_disc - delta**2)
    return math.ceil(raiz**2 / delta**2)


def main():
    arquivo = sys.argv[1] if len(sys.argv) > 1 else "resultados_exemplo.csv"
    with open(arquivo, encoding="utf-8", newline="") as f:
        linhas = list(csv.DictReader(f))

    a = [int(l["modelo_a"]) for l in linhas]
    b_ = [int(l["modelo_b"]) for l in linhas]
    n = len(linhas)

    print(f"Perguntas: {n}")
    for nome, acertos in [("Modelo A", sum(a)), ("Modelo B", sum(b_))]:
        p = acertos / n
        w1, w2 = ic_wald(acertos, n)
        s1, s2 = ic_wilson(acertos, n)
        print(f"{nome}: {acertos}/{n} = {p:.1%}  EP = {erro_padrao(p, n):.4f}  "
              f"IC95 Wald [{w1:.1%}; {w2:.1%}]  Wilson [{s1:.1%}; {s2:.1%}]")

    b = sum(1 for x, y in zip(a, b_) if x == 1 and y == 0)
    c = sum(1 for x, y in zip(a, b_) if x == 0 and y == 1)
    qui2, p_qui2, p_exato = mcnemar(b, c)
    diff = (sum(a) - sum(b_)) / n
    ep_par = math.sqrt(b + c - (b - c) ** 2 / n) / n
    print(f"Discordantes: b = {b} (só A acerta), c = {c} (só B acerta)")
    print(f"Diferença A - B = {diff:.1%}  EP pareado = {ep_par:.4f}  "
          f"IC95 [{diff - Z95 * ep_par:.1%}; {diff + Z95 * ep_par:.1%}]")
    print(f"McNemar: qui2 = {qui2:.2f}  p = {p_qui2:.3f}  (exato: p = {p_exato:.3f})")

    p_disc = (b + c) / n
    print(f"Perguntas para margem de 3 pp com p = 85%: {tamanho_amostra(0.85, 0.03)}")
    print(f"Perguntas para detectar 5 pp com {p_disc:.0%} de discordância: "
          f"{tamanho_amostra_pareado(0.05, p_disc)}")


if __name__ == "__main__":
    main()
