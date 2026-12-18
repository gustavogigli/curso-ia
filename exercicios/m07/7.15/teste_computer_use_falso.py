"""7.15: confere o pedido do computer_use_primeiro_passo.py contra um servidor HTTP falso (sem chave, sem custo)."""
import json

import anthropic
import httpx2 as httpx

import computer_use_primeiro_passo as cu

vistos = []


def responder(req: httpx.Request) -> httpx.Response:
    vistos.append(json.loads(req.content))
    return httpx.Response(200, json={
        "id": "msg_falso", "type": "message", "role": "assistant", "model": "claude-haiku-5-5", "stop_reason": "tool_use", "stop_sequence": None,
        "content": [{"type": "tool_use", "id": "toolu_1", "name": "screenshot", "toolset_name": "computer", "input": {}}],
        "usage": {"input_tokens": 4620, "output_tokens": 38},
    })


client = anthropic.Anthropic(api_key="sk-ant-falso", http_client=httpx.Client(transport=httpx.MockTransport(responder)))
resposta = cu.pedir_primeiro_passo(client)
cu.resumir(resposta)
assert vistos[0]["tools"] == [{"type": "computer_toolset_20260801"}] and vistos[0]["model"] == "claude-haiku-5-5"
assert "temperature" not in vistos[0]
print("ok")
