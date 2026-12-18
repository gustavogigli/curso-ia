"""7.12: confere as requisições do managed_agent.py contra um servidor falso (sem chave, sem custo)."""
import json

import anthropic
import httpx2 as httpx

import managed_agent

REQS = []


def responder(req: httpx.Request) -> httpx.Response:
    REQS.append((req.method, req.url.path, dict(req.headers), req.content.decode() if req.content else ""))
    caminho = req.url.path
    if caminho == "/v1/agents":
        return httpx.Response(200, json={"id": "agent_01", "type": "agent", "version": 1, "name": "x", "model": {"id": "claude-haiku-5-5"}})
    if caminho == "/v1/environments":
        return httpx.Response(200, json={"id": "env_01", "type": "environment", "name": "x"})
    if caminho == "/v1/sessions":
        return httpx.Response(200, json={"id": "sesn_01", "type": "session", "status": "idle"})
    if caminho.endswith("/events/stream"):
        eventos = [
            {"type": "agent.tool_use", "id": "e1", "name": "bash", "input": {}},
            {"type": "agent.message", "id": "e2", "content": [{"type": "text", "text": "Juro real: 10,05% ao ano."}]},
            {"type": "session.status_idle", "id": "e3"},
        ]
        corpo = "".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in eventos)
        return httpx.Response(200, headers={"content-type": "text/event-stream"}, content=corpo.encode())
    if caminho.endswith("/events"):
        return httpx.Response(200, json={"data": []})
    return httpx.Response(404, json={"type": "error", "error": {"type": "not_found_error", "message": caminho}})


client = anthropic.Anthropic(api_key="sk-ant-falso", http_client=httpx.Client(transport=httpx.MockTransport(responder)))
agente = managed_agent.criar_agente(client)
ambiente = managed_agent.criar_ambiente(client)
texto = managed_agent.rodar_sessao(client, agente, ambiente, "Calcule o juro real.")
assert "10,05" in texto, texto
for metodo, caminho, cab, corpo in REQS:
    print(metodo, caminho, "| beta:", cab.get("anthropic-beta"), "| versão:", cab.get("anthropic-version"))
assert all("managed-agents-2026-04-01" in (c.get("anthropic-beta") or "") for _, _, c, _ in REQS)
primeiro = json.loads(REQS[0][3])
assert primeiro["model"] == "claude-haiku-5-5" and primeiro["tools"][0]["type"] == "agent_toolset_20260401"
print("custo estimado (3 min, 20 mil + 3 mil tokens): US$ %.4f" % managed_agent.custo_estimado(20_000, 3_000, 3))
print("ok")
