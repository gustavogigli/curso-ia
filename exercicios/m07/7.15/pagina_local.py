"""7.15: duas páginas locais com a MESMA tabela de reuniões do Copom (dados de exemplo, fictícios).

/estatica  -> a tabela está escrita no HTML. Um download simples (urllib, web_fetch) enxerga.
/dinamica  -> a tabela é montada por JavaScript depois que a página carrega. Só um navegador de verdade enxerga.

    python pagina_local.py        (deixe rodando num terminal; abra http://127.0.0.1:8770/estatica no navegador)
"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORTA = 8770
REUNIOES = [  # DADOS FICTÍCIOS, só para o exercício
    {"reuniao": "270ª", "data": "2026-12-09", "meta_selic": "14.50"},
    {"reuniao": "269ª", "data": "2026-11-05", "meta_selic": "14.75"},
    {"reuniao": "268ª", "data": "2026-09-17", "meta_selic": "15.00"},
]

ESTATICA = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Copom (exemplo)</title></head><body>
<h1>Reuniões do Copom e meta Selic (dados de exemplo)</h1>
<table id="tabela"><thead><tr><th>Reunião</th><th>Data</th><th>Meta Selic (% a.a.)</th></tr></thead><tbody>
{linhas}
</tbody></table></body></html>"""

DINAMICA = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Copom (exemplo)</title></head><body>
<h1>Reuniões do Copom e meta Selic (dados de exemplo)</h1>
<noscript>Ative o JavaScript para ver a tabela.</noscript>
<div id="alvo">Carregando...</div>
<script>
const dados = {dados};
setTimeout(() => {{
  let html = '<table id="tabela"><thead><tr><th>Reunião</th><th>Data</th><th>Meta Selic (% a.a.)</th></tr></thead><tbody>';
  for (const d of dados) {{ html += `<tr><td>${{d.reuniao}}</td><td>${{d.data}}</td><td>${{d.meta_selic}}</td></tr>`; }}
  document.getElementById('alvo').innerHTML = html + '</tbody></table>';
}}, 300);
</script></body></html>"""


def pagina(caminho: str) -> str:
    if caminho == "/estatica":
        linhas = "\n".join(f"<tr><td>{r['reuniao']}</td><td>{r['data']}</td><td>{r['meta_selic']}</td></tr>" for r in REUNIOES)
        return ESTATICA.format(linhas=linhas)
    if caminho == "/dinamica":
        return DINAMICA.format(dados=json.dumps(REUNIOES))
    return ""


class Manipulador(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        corpo = pagina(self.path.split("?")[0])
        codigo = 200 if corpo else 404
        dados = (corpo or "não encontrado").encode("utf-8")
        self.send_response(codigo)
        self.send_header("content-type", "text/html; charset=utf-8")
        self.send_header("content-length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)


def iniciar(porta: int = PORTA) -> ThreadingHTTPServer:
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


if __name__ == "__main__":
    print(f"Páginas de exemplo em http://127.0.0.1:{PORTA}/estatica e /dinamica (Ctrl+C para parar)")
    iniciar().serve_forever()
