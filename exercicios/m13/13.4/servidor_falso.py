"""Servidor de mentira que imita /api/chat do Ollama, so para testar chat_local.py sem modelo."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class H(BaseHTTPRequestHandler):
    def do_POST(self):
        n = int(self.headers["Content-Length"])
        corpo = json.loads(self.rfile.read(n))
        if self.path.startswith("/v1/chat/completions"):
            resp = {"id": "x", "object": "chat.completion", "created": 0, "model": corpo["model"],
                    "choices": [{"index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": "(resposta falsa v1)"}}]}
            b = json.dumps(resp).encode()
            self.send_response(200); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
            return
        resp = {"model": corpo["model"], "message": {"role": "assistant", "content": "(resposta falsa) " + corpo["messages"][0]["content"][:30]}, "done": True}
        b = json.dumps(resp).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 11434), H).serve_forever()
