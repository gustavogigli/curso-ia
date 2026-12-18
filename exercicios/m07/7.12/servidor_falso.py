"""7.12: servidor HTTP falso que imita a Messages API (com streaming), para testar o SDK sem chave e sem custo.

Ele roteiriza uma conversa de 2 passos:
  1) se ainda não há tool_result na conversa: responde com tool_use da calculadora;
  2) se já há um tool_result: responde com o texto final.
Aponte o SDK para ele com a variável ANTHROPIC_BASE_URL=http://127.0.0.1:8765
"""
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORTA = 8765
REGISTRO = []  # guarda o corpo de cada requisição, para você inspecionar


def evento(tipo: str, dados: dict) -> bytes:
    return f"event: {tipo}\ndata: {json.dumps({'type': tipo, **dados})}\n\n".encode()


def ultimo_resultado_de_ferramenta(mensagens: list):
    """Procura o tool_result mais recente em qualquer mensagem (o CLI pode acrescentar avisos de sistema no fim)."""
    for mensagem in reversed(mensagens):
        if mensagem["role"] == "user" and isinstance(mensagem["content"], list):
            for bloco in mensagem["content"]:
                if bloco.get("type") == "tool_result":
                    conteudo = bloco.get("content")
                    if isinstance(conteudo, list):
                        conteudo = "".join(b.get("text", "") for b in conteudo)
                    return conteudo
    return None


def resposta_roteirizada(corpo: dict):
    """Devolve (blocos, stop_reason, entrada, saída) da resposta falsa."""
    resultado = ultimo_resultado_de_ferramenta(corpo["messages"])
    if resultado is None:
        bloco = {
            "type": "tool_use",
            "id": "toolu_falso_1",
            "name": "mcp__fin__calculadora",
            "input": {"expressao": "(13.25 + 12.25) / 2"},
        }
        # O SDK às vezes testa o nome sem prefixo; o CLI usa o nome com prefixo mcp__fin__.
        nomes = [t.get("name", "") for t in corpo.get("tools", [])]
        if "calculadora" in nomes:
            bloco["name"] = "calculadora"
        return [bloco], "tool_use", 900, 40
    texto = f"A média das duas metas da Selic é {resultado} % ao ano (cálculo feito pela ferramenta)."
    return [{"type": "text", "text": texto}], "end_turn", 1000, 30


class Manipulador(BaseHTTPRequestHandler):
    def log_message(self, *args):  # silencia o log padrão
        pass

    def _json(self, codigo: int, dados: dict):
        corpo = json.dumps(dados).encode()
        self.send_response(codigo)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        self._json(200, {"data": [], "has_more": False})

    def do_POST(self):
        tamanho = int(self.headers.get("content-length", 0))
        corpo = json.loads(self.rfile.read(tamanho) or b"{}")
        if self.path.startswith("/v1/messages/count_tokens"):
            return self._json(200, {"input_tokens": 100})
        if not self.path.startswith("/v1/messages"):
            return self._json(404, {"type": "error", "error": {"type": "not_found_error", "message": self.path}})
        REGISTRO.append({"caminho": self.path, "cabecalhos": dict(self.headers), "corpo": corpo})
        blocos, parada, entrada, saida = resposta_roteirizada(corpo)
        if not corpo.get("stream"):
            return self._json(200, {
                "id": "msg_falso", "type": "message", "role": "assistant", "model": corpo.get("model"),
                "content": blocos, "stop_reason": parada, "stop_sequence": None,
                "usage": {"input_tokens": entrada, "output_tokens": saida},
            })
        self.send_response(200)
        self.send_header("content-type", "text/event-stream")
        self.send_header("cache-control", "no-cache")
        self.end_headers()
        partes = [evento("message_start", {"message": {
            "id": "msg_falso", "type": "message", "role": "assistant", "model": corpo.get("model"),
            "content": [], "stop_reason": None, "stop_sequence": None,
            "usage": {"input_tokens": entrada, "output_tokens": 1}}})]
        for i, bloco in enumerate(blocos):
            if bloco["type"] == "text":
                partes.append(evento("content_block_start", {"index": i, "content_block": {"type": "text", "text": ""}}))
                partes.append(evento("content_block_delta", {"index": i, "delta": {"type": "text_delta", "text": bloco["text"]}}))
            else:
                partes.append(evento("content_block_start", {"index": i, "content_block": {
                    "type": "tool_use", "id": bloco["id"], "name": bloco["name"], "input": {}}}))
                partes.append(evento("content_block_delta", {"index": i, "delta": {
                    "type": "input_json_delta", "partial_json": json.dumps(bloco["input"])}}))
            partes.append(evento("content_block_stop", {"index": i}))
        partes.append(evento("message_delta", {"delta": {"stop_reason": parada, "stop_sequence": None}, "usage": {"output_tokens": saida}}))
        partes.append(evento("message_stop", {}))
        for parte in partes:
            self.wfile.write(parte)
            self.wfile.flush()


def iniciar(porta: int = PORTA) -> ThreadingHTTPServer:
    servidor = ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)
    return servidor


if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else PORTA
    servidor = iniciar(porta)
    print(f"Servidor falso em http://127.0.0.1:{porta} (Ctrl+C para parar)")
    servidor.serve_forever()
