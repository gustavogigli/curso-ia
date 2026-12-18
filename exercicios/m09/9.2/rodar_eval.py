"""9.2: roda um eval de acerto exato (classificar a decisão do Copom) e imprime acerto e intervalo de confiança.

Uso:
  python rodar_eval.py --offline                  (sem chave: usa um classificador de palavras-chave)
  python rodar_eval.py --modelo haiku             (chama a API; custo estimado abaixo)
  python rodar_eval.py --modelo sonnet --max 10
"""
import argparse
import json
import math
import re
import unicodedata
from statistics import NormalDist

# US$ por milhão de tokens (18/12/2026)
MODELOS = {
    "haiku": ("claude-haiku-5-5", 0.10, 0.50),
    "sonnet": ("claude-sonnet-5-5", 2.00, 10.00),
}
ROTULOS = ["alta", "manutencao", "corte"]
PROMPT = (
    "Leia o trecho de um comunicado do Copom (texto fictício) e diga qual foi a DECISÃO sobre a "
    "taxa Selic nesta reunião. Responda com UMA palavra, sem pontuação: alta, manutencao ou corte.\n\n"
    "Trecho: "
)


def normalizar(texto):
    """minúsculas, sem acento e sem pontuação: 'Manutenção.' vira 'manutencao'."""
    sem_acento = unicodedata.normalize("NFD", texto.lower())
    sem_acento = "".join(c for c in sem_acento if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z]", "", sem_acento)


def baseline_palavras_chave(texto):
    """Classificador bobo, sem IA: serve de piso de comparação (e de modo offline)."""
    t = normalizar(texto)
    if "elev" in t or "alta" in t:
        return "alta"
    if "reduz" in t or "corte" in t:
        return "corte"
    return "manutencao"


def wilson(acertos, n, z=NormalDist().inv_cdf(0.975)):
    p = acertos / n
    centro = (p + z**2 / (2 * n)) / (1 + z**2 / n)
    meia = (z / (1 + z**2 / n)) * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2))
    return centro - meia, centro + meia


def chamar_modelo(client, modelo, texto):
    """Devolve (resposta, tokens de entrada, tokens de saída)."""
    resposta = client.messages.create(
        model=MODELOS[modelo][0],
        max_tokens=1024,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": PROMPT + texto}],
    )
    saida = "".join(b.text for b in resposta.content if b.type == "text")
    return saida, resposta.usage.input_tokens, resposta.usage.output_tokens


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", choices=list(MODELOS), default="haiku")
    ap.add_argument("--max", type=int, default=0, help="usar só as N primeiras perguntas")
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--dados", default="perguntas_copom.jsonl")
    args = ap.parse_args()

    with open(args.dados, encoding="utf-8") as f:
        itens = [json.loads(linha) for linha in f if linha.strip()]
    if args.max:
        itens = itens[: args.max]

    client = None
    if not args.offline:
        import anthropic

        client = anthropic.Anthropic()

    nome = "baseline" if args.offline else args.modelo
    _, p_ent, p_sai = MODELOS[args.modelo]
    resultados, custo = [], 0.0
    for item in itens:
        if args.offline:
            bruto, tin, tout = baseline_palavras_chave(item["texto"]), 0, 0
        else:
            bruto, tin, tout = chamar_modelo(client, args.modelo, item["texto"])
        previsto = normalizar(bruto)
        custo += (tin * p_ent + tout * p_sai) / 1_000_000
        resultados.append(
            {"id": item["id"], "esperado": item["esperado"], "previsto": previsto,
             "acerto": int(previsto == item["esperado"]), "tokens_in": tin, "tokens_out": tout}
        )

    n = len(resultados)
    acertos = sum(r["acerto"] for r in resultados)
    p = acertos / n
    lo, hi = wilson(acertos, n)
    print(f"{nome}: {acertos}/{n} = {p:.1%}   IC95 (Wilson) [{lo:.1%}; {hi:.1%}]   custo US$ {custo:.4f}")
    for r in resultados:
        if not r["acerto"]:
            print(f"  erro no item {r['id']}: esperado={r['esperado']} previsto={r['previsto']!r}")

    saida = f"resultados_{nome}.jsonl"
    with open(saida, "w", encoding="utf-8", newline="\n") as f:
        for r in resultados:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("gravado em", saida)


if __name__ == "__main__":
    main()
