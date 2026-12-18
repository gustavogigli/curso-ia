"""7.19: mede onde o tempo vai numa execução do agente: modelo, ferramentas e total, passo a passo.

Latência total = soma, por passo, de (tempo do modelo + tempo das ferramentas). Este arquivo mede as duas partes
usando só os ganchos que o agente do 7.3 já tem: `preparar` (roda antes de cada chamada ao modelo) e `executor`.

Uso (precisa de ANTHROPIC_API_KEY; cerca de US$ 0,0005 por execução com o Haiku 5.5):
    python latencia.py "Qual era a meta da Selic em 31/01/2025 e em 31/01/2024?"
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.3"))
import agente as base  # noqa: E402


def medir(pergunta: str, **kwargs) -> dict:
    """Roda o agente e devolve {'passos': [(modelo_s, ferramentas_s), ...], 'total_s': ..., 'resposta': ..., 'custo': ...}."""
    inicios = []  # instante em que cada passo começou
    ferramentas = [0.0]  # segundos gastos em ferramentas, por passo

    def preparar(mensagens):
        inicios.append(time.perf_counter())
        ferramentas.append(0.0)

    def executor(nome, entrada):
        t0 = time.perf_counter()
        try:
            return base.executar_ferramenta(nome, entrada)
        finally:
            ferramentas[-1] += time.perf_counter() - t0

    t_inicio = time.perf_counter()
    resposta = base.rodar_agente(pergunta, preparar=preparar, executor=executor, **kwargs)
    t_fim = time.perf_counter()
    fins = inicios[1:] + [t_fim]
    passos = []
    for ini, fim, ferr in zip(inicios, fins, ferramentas[1:]):
        passos.append((max(0.0, fim - ini - ferr), ferr))
    return {"passos": passos, "total_s": t_fim - t_inicio, "resposta": resposta, "custo": base.ULTIMO["custo"]}


def imprimir(r: dict) -> None:
    print(f"{'passo':>5}{'modelo (s)':>12}{'ferramentas (s)':>17}")
    for i, (m, f) in enumerate(r["passos"], 1):
        print(f"{i:>5}{m:>12.2f}{f:>17.2f}")
    modelo = sum(m for m, _ in r["passos"])
    ferr = sum(f for _, f in r["passos"])
    print(f"total {r['total_s']:.2f} s = modelo {modelo:.2f} s + ferramentas {ferr:.2f} s | custo US$ {r['custo']:.6f}")


if __name__ == "__main__":
    pergunta = " ".join(sys.argv[1:]) or "Qual era a meta da Selic em 31/01/2025 e em 31/01/2024?"
    imprimir(medir(pergunta))
