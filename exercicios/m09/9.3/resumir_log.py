"""9.3: lê um log JSON Lines e resume: chamadas, erros, custo, latência (p50 e p95) por tarefa e modelo.

Uso: python resumir_log.py log_exemplo.jsonl
"""
import json
import sys
from collections import defaultdict
from statistics import median


def percentil(valores, q):
    """Percentil pelo método do posto mais próximo (suficiente para um painel simples)."""
    ordenado = sorted(valores)
    posicao = max(0, min(len(ordenado) - 1, round(q * (len(ordenado) - 1))))
    return ordenado[posicao]


def main():
    arquivo = sys.argv[1] if len(sys.argv) > 1 else "log_chamadas.jsonl"
    grupos = defaultdict(list)
    with open(arquivo, encoding="utf-8") as f:
        for linha in f:
            if linha.strip():
                r = json.loads(linha)
                grupos[(r["tarefa"], r["modelo"])].append(r)

    print(f"{'tarefa':<14}{'modelo':<20}{'n':>4}{'erros':>6}{'custo US$':>11}{'p50 ms':>8}{'p95 ms':>8}{'tok in':>8}{'tok out':>8}")
    total = 0.0
    for (tarefa, modelo), regs in sorted(grupos.items()):
        boas = [r for r in regs if r["ok"]]
        custo = sum(r["custo_usd"] for r in boas)
        total += custo
        lat = [r["latencia_ms"] for r in boas] or [0]
        print(f"{tarefa:<14}{modelo:<20}{len(regs):>4}{len(regs) - len(boas):>6}{custo:>11.5f}"
              f"{median(lat):>8.0f}{percentil(lat, 0.95):>8.0f}"
              f"{sum(r['tokens_in'] for r in boas):>8}{sum(r['tokens_out'] for r in boas):>8}")
    print(f"\nCusto total registrado: US$ {total:.5f}")


if __name__ == "__main__":
    main()
