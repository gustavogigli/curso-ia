"""9.2: compara dois arquivos de resultados do rodar_eval.py com o teste de McNemar.

Uso: python comparar_resultados.py resultados_haiku.jsonl resultados_sonnet.jsonl
Não chama API: custo zero.
"""
import json
import math
import sys


def ler(caminho):
    with open(caminho, encoding="utf-8") as f:
        return {r["id"]: r["acerto"] for r in map(json.loads, filter(str.strip, f))}


def main():
    a, b_ = ler(sys.argv[1]), ler(sys.argv[2])
    ids = sorted(set(a) & set(b_))
    n = len(ids)
    so_a = sum(1 for i in ids if a[i] == 1 and b_[i] == 0)
    so_b = sum(1 for i in ids if a[i] == 0 and b_[i] == 1)
    print(f"{n} perguntas em comum. A acerta {sum(a[i] for i in ids)}, B acerta {sum(b_[i] for i in ids)}.")
    print(f"Discordâncias: só A acerta = {so_a}, só B acerta = {so_b}")
    if so_a + so_b == 0:
        print("Nenhuma discordância: nada a testar.")
        return
    k, m = max(so_a, so_b), so_a + so_b
    p_exato = min(1.0, 2 * sum(math.comb(m, i) for i in range(k, m + 1)) / 2**m)
    d = (so_a - so_b) / n
    ep = math.sqrt(m - (so_a - so_b) ** 2 / n) / n
    print(f"Diferença A - B = {d:+.1%}  IC95 [{d - 1.96 * ep:+.1%}; {d + 1.96 * ep:+.1%}]  McNemar exato p = {p_exato:.3f}")


if __name__ == "__main__":
    main()
