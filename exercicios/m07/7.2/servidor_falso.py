"""7.2 (opcional): servidor HTTP falso que imita a Messages API, para testar o seu código SEM chave e SEM custo.

Terminal 1:  python servidor_falso.py
Terminal 2:  $env:ANTHROPIC_BASE_URL = "http://127.0.0.1:8765"; $env:ANTHROPIC_API_KEY = "chave-de-mentira"
             python tool_use_na_mao.py
Ele responde a primeira chamada com um tool_use da calculadora e a segunda com o texto final.
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

chamadas = []


class Manipulador(BaseHTTPRequestHandler):
    def do_POST(self):
        tamanho = int(self.headers["Content-Length"])
        corpo = json.loads(self.rfile.read(tamanho))
        chamadas.append(corpo)
        if len(chamadas) % 2 == 1:
            resposta = {
                "stop_reason": "tool_use",
                "content": [
                    {"type": "text", "text": "Vou calcular."},
                    {"type": "tool_use", "id": "toolu_falso_1", "name": "calculadora",
                     "input": {"expressao": "(13.25 - 12.25) / 12.25 * 100"}},
                ],
                "usage": {"input_tokens": 700, "output_tokens": 90},
            }
        else:
            resposta = {
                "stop_reason": "end_turn",
                "content": [{"type": "text", "text": "A alta relativa foi de cerca de 8,16%."}],
                "usage": {"input_tokens": 820, "output_tokens": 30},
            }
        resposta.update({"id": "msg_falsa", "type": "message", "role": "assistant",
                         "model": "claude-haiku-5-5", "stop_sequence": None})
        dados = json.dumps(resposta).encode("utf-8")
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)
        print(f"chamada {len(chamadas)}: {len(corpo['messages'])} mensagem(ns) recebida(s)")

    def log_message(self, *args):
        pass  # silencia o log padrão


if __name__ == "__main__":
    print("Servidor falso em http://127.0.0.1:8765 (Ctrl+C para parar)")
    HTTPServer(("127.0.0.1", 8765), Manipulador).serve_forever()
