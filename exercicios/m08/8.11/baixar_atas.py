# Capítulo 8.11: baixa as atas do Copom da API pública do Banco Central
# Uso:   python baixar_atas.py 8              (baixa as 8 atas mais recentes)
#        python baixar_atas.py --arquivo ata_exemplo.json   (lê uma resposta salva, sem internet)
# Fonte dos endpoints: https://dadosabertos.bcb.gov.br (conjunto "Documentos do Copom")
import json
import sys
from html.parser import HTMLParser
from pathlib import Path

import httpx

BASE = "https://www.bcb.gov.br/api/servico/sitebcb/copom"
PASTA = Path("atas")


class HtmlParaTexto(HTMLParser):
    # junta o texto de cada bloco (p, h1 a h6, li, tr) em uma linha própria
    BLOCOS = {"p", "h1", "h2", "h3", "h4", "h5", "h6", "li", "tr", "br"}

    def __init__(self):
        super().__init__()
        self.linhas = []
        self.atual = []

    def fechar_linha(self):
        texto = " ".join("".join(self.atual).split())
        if texto:
            self.linhas.append(texto)
        self.atual = []

    def handle_starttag(self, tag, attrs):
        if tag in self.BLOCOS:
            self.fechar_linha()

    def handle_endtag(self, tag):
        if tag in self.BLOCOS:
            self.fechar_linha()

    def handle_data(self, dado):
        self.atual.append(dado)


def html_para_texto(html):
    p = HtmlParaTexto()
    p.feed(html)
    p.fechar_linha()
    return "\n\n".join(p.linhas)  # uma linha em branco entre blocos


def salvar_ata(item):
    texto = html_para_texto(item["textoAta"])
    cabecalho = f"{item['titulo']} (publicada em {item['dataPublicacao']})\n\n"
    caminho = PASTA / f"ata_{item['nroReuniao']}.txt"
    caminho.write_text(cabecalho + texto, encoding="utf-8")
    return caminho, len(texto)


def baixar(quantidade):
    cabecalhos = {"User-Agent": "curso-ia-estudo/1.0", "Accept": "application/json"}
    with httpx.Client(headers=cabecalhos, timeout=30, follow_redirects=True) as http:
        lista = http.get(f"{BASE}/atas", params={"quantidade": quantidade})
        lista.raise_for_status()
        itens = []
        for resumo in lista.json()["conteudo"]:
            det = http.get(f"{BASE}/atas_detalhes", params={"nro_reuniao": resumo["nroReuniao"]})
            det.raise_for_status()
            itens.extend(det.json()["conteudo"])
    return itens


if __name__ == "__main__":
    PASTA.mkdir(exist_ok=True)
    if len(sys.argv) >= 3 and sys.argv[1] == "--arquivo":
        itens = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))["conteudo"]
    else:
        quantidade = int(sys.argv[1]) if len(sys.argv) > 1 else 8
        itens = baixar(quantidade)
    for item in itens:
        caminho, n = salvar_ata(item)
        print(f"{item['titulo']}: {n} caracteres (~{n // 4} tokens) em {caminho}")
