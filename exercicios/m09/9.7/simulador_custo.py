"""9.7: compara estratégias de custo (modelo, cache, lote) para uma carga de trabalho. Sem API, sem chave.

Uso: python simulador_custo.py
     python simulador_custo.py --chamadas 3000 --fixo 6000 --variavel 300 --saida 250 --expira 0.10
Preços em US$ por milhão de tokens (18/12/2026). Vale para prompts de até 100 mil tokens.
"""
import argparse

PRECOS = {"haiku": (0.10, 0.50), "sonnet": (2.00, 10.00), "opus": (4.00, 20.00)}
ESCRITA, LOTE = 1.25, 0.5
LEITURA = {"haiku": 0.10, "sonnet": 0.05, "opus": 0.05}  # leitura do cache, múltiplo da entrada


def custo_total(modelo, chamadas, fixo, variavel, saida, cache=False, lote=False, expira=0.10):
    """Custo em US$ de N chamadas com um prefixo fixo e uma parte variável.

    expira: fração das chamadas que encontram o cache vencido e pagam a escrita de novo.
    """
    p_ent, p_sai = PRECOS[modelo]
    desconto = LOTE if lote else 1.0
    if cache:
        escritas = max(1, round(chamadas * expira))
        leituras = chamadas - escritas
        entrada = (escritas * fixo * ESCRITA + leituras * fixo * LEITURA[modelo] + chamadas * variavel) * p_ent
    else:
        entrada = chamadas * (fixo + variavel) * p_ent
    saida_usd = chamadas * saida * p_sai
    return (entrada + saida_usd) * desconto / 1_000_000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chamadas", type=int, default=3000)
    ap.add_argument("--fixo", type=int, default=6000, help="tokens do prefixo repetido (sistema, regras, documento)")
    ap.add_argument("--variavel", type=int, default=300, help="tokens que mudam a cada chamada")
    ap.add_argument("--saida", type=int, default=250)
    ap.add_argument("--expira", type=float, default=0.10)
    a = ap.parse_args()

    print(f"{a.chamadas} chamadas; prefixo {a.fixo} tokens; variável {a.variavel}; saída {a.saida}; cache vence em {a.expira:.0%}\n")
    print(f"{'modelo':<8}{'normal':>10}{'cache':>10}{'lote':>10}{'cache+lote':>12}")
    for modelo in PRECOS:
        linha = [custo_total(modelo, a.chamadas, a.fixo, a.variavel, a.saida, cache=c, lote=l, expira=a.expira)
                 for c, l in ((False, False), (True, False), (False, True), (True, True))]
        print(f"{modelo:<8}" + "".join(f"{v:>10.2f}" if i < 3 else f"{v:>12.2f}" for i, v in enumerate(linha)))


if __name__ == "__main__":
    main()
