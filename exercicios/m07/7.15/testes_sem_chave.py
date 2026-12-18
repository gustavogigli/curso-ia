"""7.15: testa o coletor_web.py com páginas locais e cliente falso (sem chave, sem custo)."""
import csv
import sys
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.14"))  # cliente_falso.py
import cliente_falso as cf  # noqa: E402
import coletor_web as cw  # noqa: E402
import pagina_local  # noqa: E402

servidor = pagina_local.iniciar(8770)
threading.Thread(target=servidor.serve_forever, daemon=True).start()
try:
    est = cw.abrir_pagina("http://127.0.0.1:8770/estatica")
    din = cw.abrir_pagina("http://127.0.0.1:8770/dinamica")
    assert "270ª | 2026-12-09 | 14.50" in est, est
    assert "AVISO" in din and "270ª" not in din, din
    print("ok: a página estática é lida; a dinâmica vem vazia com aviso")

    assert cw.executar("abrir_pagina", {"url": "http://evil.example/x"}).startswith("Erro: PermissionError")
    csv_teste = cw.PASTA_SAIDA / "teste.csv"
    csv_teste.unlink(missing_ok=True)
    cw.registrar_csv("../../fora/teste.csv", "fonte", "270ª", "2026-12-09", 14.5)  # a pasta é descartada
    linhas = list(csv.DictReader(csv_teste.open(encoding="utf-8")))
    assert linhas[0]["meta_selic"] == "14.5" and list(linhas[0]) == cw.CAMPOS_CSV, linhas
    csv_teste.unlink()
    print("ok: domínio bloqueado e CSV só dentro de saida/")

    def roteiro(sistema, mensagens, ferramentas):
        feitos = cf.contar_resultados(mensagens)
        if feitos == 0:
            return cf.usar("abrir_pagina", {"url": "http://127.0.0.1:8770/estatica"})
        if feitos == 1:
            return cf.usar("registrar_csv", {"arquivo": "teste_agente.csv", "fonte": "http://127.0.0.1:8770/estatica",
                                             "reuniao": "270ª", "data": "2026-12-09", "meta_selic": 14.5})
        return cf.texto("Registrei a 270ª reunião (2026-12-09): meta Selic de 14,50% ao ano.")

    cw.base.criar_cliente = lambda: cf.ClienteFalso(roteiro)
    (cw.PASTA_SAIDA / "teste_agente.csv").unlink(missing_ok=True)
    print(cw.coletar("http://127.0.0.1:8770/estatica"))
    assert (cw.PASTA_SAIDA / "teste_agente.csv").exists()
    (cw.PASTA_SAIDA / "teste_agente.csv").unlink()
    print("ok: agente completo com cliente falso")
finally:
    servidor.shutdown()
