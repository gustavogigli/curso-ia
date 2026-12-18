"""7.19: teto de gasto mensal para os seus agentes (US$ 10 do curso, dentro dos US$ 20 que você se permite por mês).

Três camadas, da mais fina para a mais grossa:
  1. teto por tarefa: o loop para se UMA execução passar de X dólares (função `preparar` do agente do 7.3);
  2. teto mensal local: um arquivo gastos.jsonl soma o que você gastou e RECUSA rodar quando o mês estourar;
  3. limite no Console da Anthropic (capítulo 6.2): a rede de segurança que vale mesmo se o seu código tiver um bug.
Só a camada 3 é "de verdade": as camadas 1 e 2 dependem de este código estar rodando.

Uso:
    python teto_mensal.py                        # mostra o gasto do mês
    from teto_mensal import rodar_com_teto       # nos seus scripts
"""
import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.3"))
import agente as base  # noqa: E402

ARQUIVO = Path(__file__).resolve().parent / "gastos.jsonl"
TETO_CURSO_MES = 10.00  # meta do curso
TETO_ABSOLUTO_MES = 20.00  # o seu limite, somando TUDO (inclusive o Claude Code por API, se usar)
TETO_TAREFA = 0.10  # uma execução do agente nunca deveria passar de 10 centavos de dólar


class TetoExcedido(RuntimeError):
    pass


def gasto_do_mes(agora=None, arquivo=ARQUIVO) -> float:
    agora = agora or datetime.now()
    prefixo = f"{agora:%Y-%m}"
    if not arquivo.exists():
        return 0.0
    total = 0.0
    for linha in arquivo.read_text(encoding="utf-8").splitlines():
        r = json.loads(linha)
        if r["quando"].startswith(prefixo):
            total += r["custo"]
    return total


def registrar(custo: float, origem: str, agora=None, arquivo=ARQUIVO) -> None:
    agora = agora or datetime.now()
    with arquivo.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"quando": agora.isoformat(timespec="seconds"), "origem": origem, "custo": round(custo, 6)}) + "\n")


def verificar_mes(estimativa: float, arquivo=ARQUIVO, teto=TETO_CURSO_MES) -> float:
    gasto = gasto_do_mes(arquivo=arquivo)
    if gasto + estimativa > teto:
        raise TetoExcedido(f"gasto do mês US$ {gasto:.4f} + estimativa US$ {estimativa:.4f} passa do teto de US$ {teto:.2f}")
    return gasto


def rodar_com_teto(pergunta: str, estimativa: float = 0.01, teto_tarefa: float = TETO_TAREFA, arquivo=ARQUIVO, **kwargs) -> str:
    """rodar_agente do 7.3 com os tetos por tarefa e por mês. Registra o custo real no fim, mesmo se der erro."""
    verificar_mes(estimativa, arquivo=arquivo)
    original = kwargs.get("preparar")  # guarda a função do usuário (se houver) ANTES de trocar por esta

    def preparar(mensagens):
        # roda ANTES de cada chamada ao modelo; ULTIMO["custo"] é o que esta execução já gastou
        if base.ULTIMO["custo"] > teto_tarefa:
            raise TetoExcedido(f"esta tarefa já gastou US$ {base.ULTIMO['custo']:.4f} (teto por tarefa: US$ {teto_tarefa:.2f})")
        if original:
            original(mensagens)

    kwargs["preparar"] = preparar
    try:
        return base.rodar_agente(pergunta, **kwargs)
    finally:
        registrar(base.ULTIMO["custo"], pergunta[:60], arquivo=arquivo)


if __name__ == "__main__":
    g = gasto_do_mes()
    print(f"Gasto registrado neste mês: US$ {g:.4f} de US$ {TETO_CURSO_MES:.2f} (meta do curso) e US$ {TETO_ABSOLUTO_MES:.2f} (seu limite).")
    print(f"Restam US$ {TETO_CURSO_MES - g:.4f} na meta do curso.")
