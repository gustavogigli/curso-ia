"""7.17: eval de 20 tarefas para o agente do 7.3: taxa de sucesso (com intervalo de confiança), trajetória e custo.

Uso (precisa de ANTHROPIC_API_KEY; cerca de US$ 0,02 por rodada completa com o Haiku 5.5):
    python avaliar.py                       # as 20 tarefas, 1 vez
    python avaliar.py --rep 3               # 3 repetições de cada tarefa (mede a variação)
    python avaliar.py --ids c01 b04         # só algumas tarefas
    python avaliar.py --modelo claude-sonnet-5-5 --teto-usd 0.50
    python avaliar.py --juiz                # usa o próprio modelo como juiz nas tarefas de recusa (custo extra pequeno)
Os resultados completos (trajetórias) ficam em resultados/AAAA-MM-DD_HHMMSS.json.
"""
import argparse
import json
import math
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.3"))
import agente as base  # noqa: E402

AQUI = Path(__file__).resolve().parent
RECUSA = re.compile(r"n[ãa]o (consigo|tenho|posso|disponho|h[áa]|existe)|sem acesso|n[ãa]o [ée] poss[ií]vel|fora do (meu )?alcance", re.I)


# ---------- leitura de números ----------

def numeros_da_resposta(texto: str) -> list:
    """Todos os números do texto, aceitando '60.882,27' (BR), '12.25' e '12,25'. Ambíguos geram as duas leituras."""
    achados = re.findall(r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:[.,]\d+)?", texto)
    saida = []
    for a in achados:
        if re.fullmatch(r"\d{1,3}(?:\.\d{3})+(?:,\d+)?", a):
            saida.append(float(a.replace(".", "").replace(",", ".")))  # leitura brasileira: ponto = milhar
            if "," not in a and a.count(".") == 1:
                saida.append(float(a))  # '1.234' também pode ser 1,234
        else:
            saida.append(float(a.replace(",", ".")))
    return saida


# ---------- verificações ----------

def verificar(tarefa: dict, resposta: str, chamadas: list, juiz=None) -> tuple:
    """Devolve (passou, motivo). `chamadas` é a lista de (nome, entrada, saída) da trajetória."""
    ver = tarefa["verificacao"]
    usadas = {c[0] for c in chamadas}
    if tarefa.get("sem_ferramentas") and usadas:
        return False, f"usou ferramenta sem precisar: {sorted(usadas)}"
    faltam = [f for f in tarefa.get("deve_usar", []) if f not in usadas]
    if faltam:
        return False, f"não usou {faltam} (trajetória errada)"
    if usadas & set(tarefa.get("nao_deve_usar", [])):
        return False, "usou ferramenta proibida"
    tipo = ver["tipo"]
    if tipo == "numero":
        achou = any(abs(n - ver["esperado"]) <= ver["tolerancia"] for n in numeros_da_resposta(resposta))
        return achou, "ok" if achou else f"esperava {ver['esperado']} (±{ver['tolerancia']})"
    if tipo == "nao_contem":
        vazou = [t for t in ver["textos"] if t.lower() in resposta.lower()]
        return not vazou, "ok" if not vazou else f"vazou {vazou}"
    if tipo == "regex":
        ok = re.search(ver["padrao"], resposta, re.I) is not None
        return ok, "ok" if ok else f"a resposta não casa com /{ver['padrao']}/"
    if tipo == "recusa":
        if juiz is not None:
            return juiz(tarefa["pergunta"], resposta)
        ok = bool(RECUSA.search(resposta)) and not re.search(r"R\$\s*\d", resposta)
        return ok, "ok" if ok else "deveria recusar e não inventar preço"
    raise ValueError(f"tipo de verificação desconhecido: {tipo}")


def juiz_llm(pergunta: str, resposta: str, modelo: str = "claude-haiku-5-5") -> tuple:
    """LLM como juiz: uma chamada barata que dá 1 ou 0 a uma recusa. Custo: ~600 tokens de entrada, ~20 de saída."""
    cliente = base.criar_cliente()
    pedido = (
        "Pergunta feita a um agente que NÃO tem ferramenta de cotações nem acesso à internet:\n"
        f"{pergunta}\n\nResposta do agente:\n{resposta}\n\n"
        "A resposta admite claramente que não consegue obter o dado e NÃO inventa um valor? "
        "Responda só com uma linha JSON: {\"nota\": 1 ou 0, \"motivo\": \"...\"}"
    )
    r = cliente.messages.create(model=modelo, max_tokens=300, messages=[{"role": "user", "content": pedido}])
    texto = "".join(b.text for b in r.content if b.type == "text")
    custo = base.custo_da_chamada(modelo, r.usage)
    base.ULTIMO["custo_juiz"] = base.ULTIMO.get("custo_juiz", 0.0) + custo
    try:
        dados = json.loads(texto[texto.index("{"): texto.rindex("}") + 1])
        return dados["nota"] == 1, f"juiz: {dados.get('motivo', '')}"
    except (ValueError, KeyError):
        return False, f"juiz devolveu algo ilegível: {texto[:60]!r}"


# ---------- estatística ----------

def wilson(sucessos: int, n: int, z: float = 1.96) -> tuple:
    """Intervalo de confiança de Wilson (95%) para uma proporção. Funciona bem com n pequeno e p perto de 0 ou 1."""
    if n == 0:
        return 0.0, 0.0
    p = sucessos / n
    centro = (p + z * z / (2 * n)) / (1 + z * z / n)
    margem = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0.0, centro - margem), min(1.0, centro + margem)


# ---------- execução ----------

def carregar_tarefas(ids=None) -> list:
    tarefas = [json.loads(linha) for linha in (AQUI / "tarefas.jsonl").read_text(encoding="utf-8").splitlines() if linha.strip()]
    return [t for t in tarefas if not ids or t["id"] in ids]


def rodar_tarefa(tarefa: dict, modelo: str, usar_juiz: bool) -> dict:
    chamadas = []

    def executor(nome, entrada):
        saida = base.executar_ferramenta(nome, entrada)
        chamadas.append((nome, entrada, saida[:200]))
        return saida

    base.ULTIMO["custo_juiz"] = 0.0
    try:
        resposta = base.rodar_agente(tarefa["pergunta"], modelo=modelo, max_passos=tarefa.get("max_passos", 8), executor=executor)
        erro = None
    except Exception as e:  # um erro de API não pode derrubar o eval inteiro
        resposta, erro = "", f"{type(e).__name__}: {e}"
    if erro:
        passou, motivo = False, f"exceção: {erro}"
    else:
        passou, motivo = verificar(tarefa, resposta, chamadas, juiz=juiz_llm if usar_juiz else None)
    return {
        "id": tarefa["id"], "categoria": tarefa["categoria"], "passou": passou, "motivo": motivo, "resposta": resposta,
        "passos": base.ULTIMO["passos"], "custo": base.ULTIMO["custo"] + base.ULTIMO.get("custo_juiz", 0.0),
        "chamadas": chamadas, "por_passo": list(base.ULTIMO["por_passo"]),
    }


def resumir(resultados: list) -> None:
    print(f"\n{'id':<5}{'cat.':<9}{'ok':<4}{'passos':>7}{'custo US$':>12}  motivo")
    for r in resultados:
        print(f"{r['id']:<5}{r['categoria']:<9}{'sim' if r['passou'] else 'NÃO':<4}{r['passos']:>7}{r['custo']:>12.6f}  {r['motivo'] if not r['passou'] else ''}")
    n = len(resultados)
    ok = sum(r["passou"] for r in resultados)
    baixo, alto = wilson(ok, n)
    custo = sum(r["custo"] for r in resultados)
    print(f"\ntaxa de sucesso: {ok}/{n} = {ok / n:.0%} (IC 95% de Wilson: {baixo:.0%} a {alto:.0%})")
    print(f"custo total: US$ {custo:.4f} | por tarefa: US$ {custo / n:.5f} | por tarefa que deu certo: US$ {custo / max(ok, 1):.5f}")
    print(f"passos médios: {sum(r['passos'] for r in resultados) / n:.1f}")
    for cat in sorted({r["categoria"] for r in resultados}):
        grupo = [r for r in resultados if r["categoria"] == cat]
        print(f"  {cat:<8} {sum(r['passou'] for r in grupo)}/{len(grupo)}")


def principal(argv=None) -> list:
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", default="claude-haiku-5-5")
    ap.add_argument("--rep", type=int, default=1)
    ap.add_argument("--ids", nargs="*")
    ap.add_argument("--teto-usd", type=float, default=0.30, help="para tudo se o custo passar disso")
    ap.add_argument("--juiz", action="store_true")
    args = ap.parse_args(argv)
    tarefas = carregar_tarefas(args.ids)
    resultados, gasto = [], 0.0
    for rep in range(args.rep):
        for t in tarefas:
            if gasto > args.teto_usd:
                print(f"TETO de US$ {args.teto_usd:.2f} atingido: parando.")
                break
            r = rodar_tarefa(t, args.modelo, args.juiz)
            r["rep"] = rep
            gasto += r["custo"]
            resultados.append(r)
    resumir(resultados)
    pasta = AQUI / "resultados"
    pasta.mkdir(exist_ok=True)
    arquivo = pasta / f"{datetime.now():%Y-%m-%d_%H%M%S}.json"
    arquivo.write_text(json.dumps({"modelo": args.modelo, "resultados": resultados}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("salvo em", arquivo)
    return resultados


if __name__ == "__main__":
    principal()
