"""7.19: testa a planilha de custo e os tetos, sem chave e sem custo."""
import csv
import sys
import tempfile
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.14"))
import cliente_falso as cf  # noqa: E402
import custo_planilha as cp  # noqa: E402
import latencia  # noqa: E402
import time  # noqa: E402
import teto_mensal as tm  # noqa: E402

# 1) Conferência manual da conta com cache. Passos: (1000 entrada, 100 saída) e (1300, 100), no Haiku 5.5.
passos = [(1000, 100), (1300, 100)]
sem = (1000 * 0.10 + 100 * 0.50 + 1300 * 0.10 + 100 * 0.50) / 1e6  # 150 + 180 = 330 -> US$ 0,000330
com = (1000 * 0.125 + 100 * 0.50 + 1000 * 0.01 + 300 * 0.125 + 100 * 0.50) / 1e6
assert abs(cp.custo_sem_cache(passos, "claude-haiku-5-5") - sem) < 1e-12
assert abs(cp.custo_com_cache(passos, "claude-haiku-5-5") - com) < 1e-12, (cp.custo_com_cache(passos, "claude-haiku-5-5"), com)
print(f"ok: conta à mão = código (sem cache US$ {sem:.6f}; com cache US$ {com:.6f})")
assert cp.custo_com_cache([(300, 50), (400, 50)], "claude-haiku-5-5") == cp.custo_sem_cache([(300, 50), (400, 50)], "claude-haiku-5-5")
print("ok: abaixo de 512 tokens o cache não muda o custo")

with tempfile.TemporaryDirectory() as pasta:
    saida = Path(pasta) / "c.csv"
    linhas = cp.principal(None, str(saida))
    leitura = list(csv.reader(saida.open(encoding="utf-8-sig"), delimiter=";"))
    assert leitura[0][0] == "tarefa" and leitura[-1][0] == "MÉDIA" and "," in leitura[1][3]
    print("ok: CSV com ';' e vírgula decimal")

# 2) Teto mensal com um arquivo temporário.
with tempfile.TemporaryDirectory() as pasta:
    arq = Path(pasta) / "gastos.jsonl"
    tm.registrar(9.995, "teste", arquivo=arq)
    tm.registrar(7.0, "mês passado", agora=datetime(2020, 1, 1), arquivo=arq)  # não conta no mês atual
    assert abs(tm.gasto_do_mes(arquivo=arq) - 9.995) < 1e-9
    try:
        tm.verificar_mes(0.01, arquivo=arq)
        raise AssertionError("deveria recusar")
    except tm.TetoExcedido as e:
        print("ok: recusou no teto mensal:", e)

    # 3) Teto por tarefa: o 'modelo' falso nunca para de pedir ferramentas; o teto corta.
    def roteiro(sistema, mensagens, ferramentas):
        return cf.usar("calculadora", {"expressao": "1+1"})

    tm.base.criar_cliente = lambda: cf.ClienteFalso(roteiro)
    arq2 = Path(pasta) / "g2.jsonl"
    try:
        tm.rodar_com_teto("loop infinito", teto_tarefa=0.0005, arquivo=arq2, max_passos=50)
        raise AssertionError("deveria parar")
    except tm.TetoExcedido as e:
        print("ok: parou a tarefa:", e)
    assert tm.base.ULTIMO["passos"] < 50
    assert tm.gasto_do_mes(arquivo=arq2) > 0  # o gasto foi registrado mesmo com o erro
    print(f"ok: gasto registrado mesmo com erro (US$ {tm.gasto_do_mes(arquivo=arq2):.6f})")

# 4) Latência: o "modelo" falso dorme 0,05 s por passo e a "ferramenta" 0,03 s; a medição separa as duas partes.
def roteiro_lento(sistema, mensagens, ferramentas):
    time.sleep(0.05)
    if cf.contar_resultados(mensagens) == 0:
        return cf.usar("calculadora", {"expressao": "2+2"})
    return cf.texto("4")


lat_original = latencia.base.executar_ferramenta


def ferramenta_lenta(nome, entrada):
    time.sleep(0.03)
    return lat_original(nome, entrada)


latencia.base.executar_ferramenta = ferramenta_lenta
latencia.base.criar_cliente = lambda: cf.ClienteFalso(roteiro_lento)
r = latencia.medir("quanto é 2+2?")
latencia.base.executar_ferramenta = lat_original
assert len(r["passos"]) == 2
assert 0.04 < r["passos"][0][0] < 0.2 and 0.025 < r["passos"][0][1] < 0.2, r["passos"]
assert r["passos"][1][1] == 0.0
assert abs(sum(m + f for m, f in r["passos"]) - r["total_s"]) < 0.05
print(f"ok: latência separada em modelo ({sum(m for m, _ in r['passos']):.2f} s) e ferramenta ({sum(f for _, f in r['passos']):.2f} s)")
print("todos os testes passaram")
