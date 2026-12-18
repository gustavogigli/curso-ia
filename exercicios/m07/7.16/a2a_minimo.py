"""7.16: um servidor e um cliente A2A mínimos, só com a biblioteca padrão (http.server e urllib), para VER o protocolo.

Não é o SDK oficial (`a2a-sdk`): é o menor exemplo possível das três ideias centrais do A2A:
  1. Agent Card: um JSON público em /.well-known/agent-card.json que diz quem é o agente e o que ele sabe fazer.
  2. SendMessage: uma chamada JSON-RPC 2.0 com uma mensagem (role + parts).
  3. Task: o trabalho tem identificador e estado (TASK_STATE_COMPLETED...), e o resultado vem como artifact.

Formato conferido na especificação do protocolo (github.com/a2aproject/A2A, docs/specification.md), em 18/12/2026.
Execute: python a2a_minimo.py   (sobe o servidor, consulta o Agent Card, envia uma pergunta e mostra a Task)
"""
import json
import threading
import urllib.request
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORTA = 8780

AGENT_CARD = {
    "name": "Analista de juros",
    "description": "Responde perguntas sobre a taxa Selic usando dados do Banco Central.",
    "supportedInterfaces": [
        {"url": f"http://127.0.0.1:{PORTA}/a2a", "protocolBinding": "JSONRPC", "protocolVersion": "1.0"}
    ],
    "version": "1.0.0",
    "capabilities": {"streaming": False, "pushNotifications": False},
    "defaultInputModes": ["text/plain"],
    "defaultOutputModes": ["text/plain"],
    "skills": [
        {
            "id": "selic",
            "name": "Meta da Selic",
            "description": "Informa a meta da Selic numa data.",
            "tags": ["selic", "juros", "banco-central"],
            "examples": ["Qual era a meta da Selic em 31/01/2025?"],
        }
    ],
}


def agente_padrao(texto: str) -> str:
    """O 'cérebro' do servidor. Num caso real seria o agente do 7.3 ou do 7.12; aqui é uma resposta fixa."""
    return f"(resposta de exemplo) Recebi: {texto!r}. Em 31/01/2025 a meta da Selic era 13,25% ao ano."


def criar_servidor(agente=agente_padrao, porta: int = PORTA) -> ThreadingHTTPServer:
    class Manipulador(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _enviar(self, codigo: int, dados: dict):
            corpo = json.dumps(dados, ensure_ascii=False).encode("utf-8")
            self.send_response(codigo)
            self.send_header("content-type", "application/json")
            self.send_header("content-length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)

        def do_GET(self):
            if self.path == "/.well-known/agent-card.json":
                return self._enviar(200, AGENT_CARD)
            self._enviar(404, {"erro": "não encontrado"})

        def do_POST(self):
            requisicao = json.loads(self.rfile.read(int(self.headers["content-length"])))
            if requisicao.get("method") != "SendMessage":
                return self._enviar(200, {"jsonrpc": "2.0", "id": requisicao.get("id"),
                                          "error": {"code": -32601, "message": "método não suportado"}})
            partes = requisicao["params"]["message"]["parts"]
            pergunta = " ".join(p.get("text", "") for p in partes)
            resposta = agente(pergunta)
            tarefa = {
                "id": str(uuid.uuid4()),
                "contextId": str(uuid.uuid4()),
                "status": {"state": "TASK_STATE_COMPLETED"},
                "artifacts": [{"artifactId": str(uuid.uuid4()), "name": "resposta", "parts": [{"text": resposta}]}],
            }
            self._enviar(200, {"jsonrpc": "2.0", "id": requisicao["id"], "result": {"task": tarefa}})

    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


def descobrir(base_url: str) -> dict:
    with urllib.request.urlopen(f"{base_url}/.well-known/agent-card.json", timeout=10) as r:
        return json.load(r)


def enviar_mensagem(url: str, texto: str) -> dict:
    corpo = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "SendMessage",
        "params": {"message": {"role": "ROLE_USER", "messageId": str(uuid.uuid4()), "parts": [{"text": texto}]}},
    }
    pedido = urllib.request.Request(url, data=json.dumps(corpo).encode("utf-8"), headers={"content-type": "application/json"})
    with urllib.request.urlopen(pedido, timeout=30) as r:
        return json.load(r)["result"]["task"]


if __name__ == "__main__":
    servidor = criar_servidor()
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    cartao = descobrir(f"http://127.0.0.1:{PORTA}")
    print("agente descoberto:", cartao["name"], "| habilidades:", [s["id"] for s in cartao["skills"]])
    url = cartao["supportedInterfaces"][0]["url"]
    tarefa = enviar_mensagem(url, "Qual era a meta da Selic em 31/01/2025?")
    print("estado da tarefa:", tarefa["status"]["state"])
    print("resultado:", tarefa["artifacts"][0]["parts"][0]["text"])
    servidor.shutdown()
