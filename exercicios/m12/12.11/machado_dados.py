"""Baixa e prepara o texto dos romances de Machado de Assis (dominio publico).

Fonte: corpus "machado" do NLTK (nltk_data), com a obra completa publicada em
http://machado.mec.gov.br/ . O README do corpus diz "Public Domain".

Uso:  python machado_dados.py
Cria a pasta dados/ com machado.zip (baixado) e machado_romances.txt (limpo).
"""
import re
import urllib.request
import zipfile
from pathlib import Path

URL = ("https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/"
       "packages/corpora/machado.zip")
PASTA = Path(__file__).parent / "dados"
ZIP = PASTA / "machado.zip"
SAIDA = PASTA / "machado_romances.txt"


def baixar():
    PASTA.mkdir(exist_ok=True)
    if not ZIP.exists():
        print("Baixando o corpus (6 MB)...")
        urllib.request.urlretrieve(URL, ZIP)


def limpar(texto):
    """Junta as linhas quebradas no meio do paragrafo e padroniza simbolos."""
    texto = texto.replace("\r\n", "\n").replace("\xa0", " ")
    # o corpus esta em Windows-1252: travessoes e aspas "curvas" viram simbolos simples
    for velho in ("\u2014", "\u2013"):
        texto = texto.replace(velho, "-")
    for velho in ("\u201c", "\u201d", "\u2018", "\u2019"):
        texto = texto.replace(velho, '"')
    paragrafos = re.split(r"\n\s*\n", texto)
    paragrafos = [re.sub(r"\s+", " ", p).strip() for p in paragrafos]
    return "\n".join(p for p in paragrafos if p)


def preparar():
    baixar()
    partes = []
    with zipfile.ZipFile(ZIP) as z:
        nomes = sorted(n for n in z.namelist()
                       if n.startswith("machado/romance/") and n.endswith(".txt"))
        for nome in nomes:
            # os arquivos do corpus estao em Windows-1252
            partes.append(limpar(z.read(nome).decode("cp1252", errors="replace")))
    texto = "\n".join(partes)
    SAIDA.write_text(texto, encoding="utf-8")
    return texto


def carregar():
    """Devolve o texto limpo (prepara na primeira vez)."""
    if SAIDA.exists():
        return SAIDA.read_text(encoding="utf-8")
    return preparar()


if __name__ == "__main__":
    t = carregar()
    print(f"{len(t):,} caracteres, {len(set(t))} simbolos distintos")
    print(t[:300])
