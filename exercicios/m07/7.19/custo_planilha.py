"""7.19: planilha de custo por tarefa: quanto custa cada execução com e sem cache de prompt e com modelos diferentes.

Modelo de custo (por passo k do agente, com T_k tokens de entrada no total e S_k tokens de saída):
    sem cache:  C_k = T_k * p_in + S_k * p_out
    com cache:  C_k = L_k * 0,1*p_in + E_k * 1,25*p_in + S_k * p_out
        L_k = tokens lidos do cache (o prompt inteiro do passo anterior, T_(k-1))
        E_k = tokens escritos no cache (a parte nova, T_k - T_(k-1)); no passo 1, E_1 = T_1
Abaixo do mínimo de 512 tokens (Haiku 5.5) o cache não age: o código trata isso.

Uso:
    python custo_planilha.py                              # usa tarefas de exemplo
    python custo_planilha.py ../7.17/resultados/XXXX.json # usa as trajetórias reais do seu eval do 7.17
Gera custo_por_tarefa.csv (abre no Excel: separador ';' e vírgula decimal).
"""
import csv
import json
import sys
from pathlib import Path

# US$ por milhão de tokens (entrada, saída), prompts até 100 mil tokens. Fonte: página de preços da Anthropic, 18/12/2026.
PRECOS = {
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-opus-5-5": (4.00, 20.00),
}
MULT_ESCRITA, MULT_LEITURA = 1.25, 0.10  # cache de 5 minutos; Sonnet 5.5 e Opus 5.5 leem a 0,05x (ver nota no capítulo)
LEITURA_ESPECIAL = {"claude-sonnet-5-5": 0.05, "claude-opus-5-5": 0.05}
MINIMO_CACHE = 512

EXEMPLO = {  # (entrada_total, saída) por passo; formatos parecidos com os do agente do 7.3
    "selic_2_datas": [(900, 80), (1100, 60), (1250, 90)],
    "release_4_indicadores": [(950, 70), (1400, 60), (1500, 60), (1600, 60), (1700, 60), (1800, 150)],
    "analise_longa_com_arquivo": [(1000, 90), (3600, 80), (3800, 80), (4000, 80), (4200, 300)],
}


def custo_sem_cache(passos, modelo):
    p_in, p_out = PRECOS[modelo]
    return sum(t * p_in + s * p_out for t, s in passos) / 1e6


def custo_com_cache(passos, modelo):
    p_in, p_out = PRECOS[modelo]
    mult_leitura = LEITURA_ESPECIAL.get(modelo, MULT_LEITURA)
    total, anterior = 0.0, 0
    for t, s in passos:
        if t < MINIMO_CACHE:
            total += t * p_in + s * p_out  # abaixo do mínimo: preço cheio
            anterior = 0
            continue
        lidos = anterior if anterior >= MINIMO_CACHE else 0
        escritos = t - lidos
        total += lidos * mult_leitura * p_in + escritos * MULT_ESCRITA * p_in + s * p_out
        anterior = t
    return total / 1e6


def custo_roteado(passos, modelo_barato="claude-haiku-5-5", modelo_forte="claude-sonnet-5-5"):
    """Passos intermediários (chamar ferramentas) no modelo barato; só o último (a resposta final) no forte."""
    return custo_sem_cache(passos[:-1], modelo_barato) + custo_sem_cache(passos[-1:], modelo_forte)


def carregar(caminho):
    if not caminho:
        return EXEMPLO
    dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
    return {f"{r['id']}": [tuple(p) for p in r["por_passo"]] for r in dados["resultados"] if r["por_passo"]}


def formatar(valor, casas=6):
    return f"{valor:.{casas}f}".replace(".", ",")


def principal(caminho=None, saida="custo_por_tarefa.csv"):
    tarefas = carregar(caminho)
    colunas = ["tarefa", "passos", "tokens_entrada", "haiku_sem_cache", "haiku_com_cache", "sonnet_sem_cache", "sonnet_com_cache",
               "opus_sem_cache", "roteado_haiku_sonnet"]
    linhas = []
    for nome, passos in tarefas.items():
        h, s, o = "claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5"
        linhas.append([nome, len(passos), sum(t for t, _ in passos), custo_sem_cache(passos, h), custo_com_cache(passos, h),
                       custo_sem_cache(passos, s), custo_com_cache(passos, s), custo_sem_cache(passos, o), custo_roteado(passos)])
    medias = ["MÉDIA", sum(l[1] for l in linhas) / len(linhas), sum(l[2] for l in linhas) / len(linhas)] + [
        sum(l[i] for l in linhas) / len(linhas) for i in range(3, len(colunas))]
    linhas.append(medias)
    with open(saida, "w", newline="", encoding="utf-8-sig") as f:
        escritor = csv.writer(f, delimiter=";")
        escritor.writerow(colunas)
        for l in linhas:
            escritor.writerow([l[0], formatar(l[1], 1), formatar(l[2], 0)] + [formatar(v) for v in l[3:]])
    print(f"{'tarefa':<28}" + "".join(f"{c[:11]:>13}" for c in colunas[3:]))
    for l in linhas:
        print(f"{str(l[0]):<28}" + "".join(f"{v:>13.6f}" for v in l[3:]))
    print(f"\nsalvo em {saida}")
    return linhas


if __name__ == "__main__":
    principal(sys.argv[1] if len(sys.argv) > 1 else None)
