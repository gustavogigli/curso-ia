"""7.15: roda o coletor_browser_use.py com um "modelo" roteirizado (sem chave) e um Chrome/Edge local de verdade.

Rode no venv com browser-use instalado. No Windows o Chrome ou o Edge são achados sozinhos;
no Linux, informe o caminho: python testes_browser_use.py /usr/bin/google-chrome
"""
import os
import sys
import threading

os.environ.setdefault("ANONYMIZED_TELEMETRY", "false")
import coletor_browser_use as c  # noqa: E402
import pagina_local  # noqa: E402
from browser_use import Browser  # noqa: E402
from pydantic_ai.messages import ModelResponse, ToolCallPart  # noqa: E402
from pydantic_ai.models.function import FunctionModel  # noqa: E402

servidor = pagina_local.iniciar(8770)
threading.Thread(target=servidor.serve_forever, daemon=True).start()
passo = {"n": 0}


def roteiro(mensagens, info):
    passo["n"] += 1
    if passo["n"] == 1:
        codigo = (
            "goto_url('http://127.0.0.1:8770/dinamica'); wait_for_load(); wait_for_element('#tabela'); "
            "print(js(\"return document.querySelector('#tabela tbody tr').innerText\"))"
        )
        return ModelResponse(parts=[ToolCallPart("python", {"code": codigo})])
    return ModelResponse(parts=[ToolCallPart("finish", {"result": '{"reuniao":"270ª","data":"2026-12-09","meta_selic":14.5}'})])


caminho = sys.argv[1] if len(sys.argv) > 1 else None
navegador = Browser("chromium", headless=True, **({"executable_path": caminho} if caminho else {}))
try:
    agente = c.montar_agente("http://127.0.0.1:8770/dinamica", llm=FunctionModel(roteiro), browser=navegador)
    resultado = agente.run_sync(max_steps=5)
    assert '"meta_selic":14.5' in resultado.final_result(), resultado.final_result()
    print("ok: o navegador carregou a página dinâmica e leu a tabela montada por JavaScript:", resultado.final_result())
finally:
    servidor.shutdown()
