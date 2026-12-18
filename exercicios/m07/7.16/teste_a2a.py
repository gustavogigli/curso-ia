"""7.16: testa o a2a_minimo.py e confere o Agent Card contra o tipo oficial do SDK (a2a-sdk), se instalado."""
import threading

import a2a_minimo as m

servidor = m.criar_servidor(porta=8781)
threading.Thread(target=servidor.serve_forever, daemon=True).start()
try:
    cartao = m.descobrir("http://127.0.0.1:8781")
    tarefa = m.enviar_mensagem("http://127.0.0.1:8781/a2a", "Qual era a meta da Selic em 31/01/2025?")
finally:
    servidor.shutdown()
assert cartao["name"] == "Analista de juros"
assert tarefa["status"]["state"] == "TASK_STATE_COMPLETED"
assert "13,25" in tarefa["artifacts"][0]["parts"][0]["text"]
print("ok: descoberta e SendMessage")

try:
    from a2a.types import AgentCard
    from google.protobuf.json_format import ParseDict
except ImportError:
    print("(a2a-sdk não instalado: pulei a validação do Agent Card)")
else:
    cartao_sdk = ParseDict(m.AGENT_CARD, AgentCard())  # levanta erro se um campo não existir no tipo oficial
    print("ok: o Agent Card é aceito pelo tipo AgentCard do a2a-sdk:", cartao_sdk.name)
