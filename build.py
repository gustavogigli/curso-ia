"""Gera site/index.html, o hub do curso, com a apostila, os quizzes, as provas, os projetos e os arquivos embutidos.

Uso (na pasta do curso):  python build.py
Só usa a biblioteca padrão do Python.
"""
import base64
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SITE = RAIZ / "site"
REPO = "https://github.com/gustavogigli/curso-ia"


def ler(caminho):
    return (RAIZ / caminho).read_text(encoding="utf-8")


def ler_glossario():
    """Cada termo é uma linha: - **Termo** (tradução): definição. [X.Y]"""
    padrao = re.compile(r"^- \*\*(.+?)\*\*(?: \((.+?)\))?: (.+?)(?: \[(\d+\.\d+)\])?\s*$")
    termos = []
    for n, linha in enumerate(ler("glossario.md").splitlines(), 1):
        if not linha.startswith("- **"):
            continue
        m = padrao.match(linha)
        if not m:
            sys.exit(f"glossario.md, linha {n}: formato inválido:\n  {linha}")
        termo, traducao, definicao, capitulo = m.groups()
        termos.append({"termo": termo, "traducao": traducao or "", "definicao": definicao, "capitulo": capitulo or ""})
    return termos


def ler_json(caminho):
    try:
        return json.loads(caminho.read_text(encoding="utf-8"))
    except json.JSONDecodeError as erro:
        sys.exit(f"{caminho.relative_to(RAIZ)}: JSON inválido ({erro})")


def ler_quizzes():
    return [ler_json(p) for p in sorted((RAIZ / "quizzes").glob("m*.json"))]


def ler_provas():
    """Junta cada prova (sem respostas) com o seu gabarito, pela id de cada questão."""
    provas = []
    for p in sorted((RAIZ / "provas").glob("*.json")):
        prova = ler_json(p)
        gabarito_path = RAIZ / "provas" / "gabaritos" / p.name
        gabarito = {q["id"]: q for q in ler_json(gabarito_path)["questoes"]} if gabarito_path.exists() else {}
        for q in prova["questoes"]:
            g = gabarito.get(q["id"])
            if g is None:
                sys.exit(f"{p.name}: a questão {q['id']} não tem gabarito em provas/gabaritos/{p.name}")
            q["correta"] = g["correta"]
            q["explicacao"] = g.get("explicacao", "")
        provas.append(prova)
    return provas


# Arquivos do repositório que o hub mostra e deixa baixar (exercícios, guias, enunciados, notas).
# Ficam de fora: o próprio site, o que já vai embutido de outro jeito e os gabaritos (que só abrem depois da prova).
INCLUIR = ["README.md", "CLAUDE.md", ".claude/agents", "exercicios", "portfolio", "provas", "notas"]
IGNORAR_PASTAS = {"__pycache__", ".venv", "venv", "node_modules", ".git", ".pytest_cache", ".ipynb_checkpoints", "gabaritos"}


def ler_arquivos():
    arquivos = []
    for item in INCLUIR:
        base = RAIZ / item
        candidatos = [base] if base.is_file() else sorted(p for p in base.rglob("*") if p.is_file())
        for p in candidatos:
            rel = p.relative_to(RAIZ).as_posix()
            if set(p.relative_to(RAIZ).parts[:-1]) & IGNORAR_PASTAS:
                continue
            if rel.startswith("provas/") and rel.count("/") == 1 and rel.endswith(".json"):
                continue  # questões objetivas: já vão no modo prova
            if p.name == ".env" or (p.name.startswith(".env") and not p.name.endswith(".example")):
                continue  # nunca embutir segredos
            if p.suffix in {".pyc", ".pyo"} or p.stat().st_size > 1_000_000:
                continue
            dados = p.read_bytes()
            try:
                arquivos.append({"p": rel, "t": dados.decode("utf-8")})
            except UnicodeDecodeError:
                arquivos.append({"p": rel, "b": base64.b64encode(dados).decode()})
    arquivos.sort(key=lambda a: a["p"])
    return arquivos


def ler_projetos():
    """Lê a tabela de portfolio/README.md: | n | projeto | liberado após | [guia](arquivo) |"""
    projetos = []
    for linha in ler("portfolio/README.md").splitlines():
        m = re.match(r"^\| (\d+) \| (.+?) \| (.+?) \| \[[^\]]+\]\(([^)]+\.md)\) \|", linha)
        if m:
            n, titulo, apos, arquivo = m.groups()
            projetos.append({"n": f"{int(n):02d}", "titulo": titulo, "apos": [int(x) for x in re.findall(r"\d+", apos)], "arquivo": "portfolio/" + arquivo})
    if not projetos:
        sys.exit("portfolio/README.md: tabela de projetos não encontrada")
    return projetos


def ler_gabaritos():
    return {p.stem: p.read_text(encoding="utf-8") for p in sorted((RAIZ / "provas" / "gabaritos").glob("*.md"))}


def fonte_css():
    regras = []
    fontes = [
        ("Inter", 400, "inter-latin-400-normal.woff2"),
        ("Inter", 600, "inter-latin-600-normal.woff2"),
        ("Inter", 700, "inter-latin-700-normal.woff2"),
        ("JetBrains Mono", 400, "jetbrains-mono-latin-400-normal.woff2"),
        ("JetBrains Mono", 500, "jetbrains-mono-latin-500-normal.woff2"),
    ]
    for familia, peso, arquivo in fontes:
        dados = base64.b64encode((SITE / "vendor" / "fonts" / arquivo).read_bytes()).decode()
        regras.append(
            f"@font-face{{font-family:'{familia}';font-style:normal;font-weight:{peso};font-display:swap;"
            f"src:url(data:font/woff2;base64,{dados}) format('woff2')}}"
        )
    return "\n".join(regras)


def katex_css():
    css = (SITE / "vendor" / "katex.min.css").read_text(encoding="utf-8")
    pasta = SITE / "vendor" / "katex-fonts"

    def trocar(m):
        arquivo = pasta / Path(m.group(1)).name
        dados = base64.b64encode(arquivo.read_bytes()).decode()
        return f"url(data:font/woff2;base64,{dados}) format(\"woff2\")"

    css = re.sub(r"url\(fonts/([^)]+\.woff2)\) format\(\"woff2\"\)", trocar, css)
    # remove as alternativas .woff e .ttf, que não vêm junto
    css = re.sub(r",url\(fonts/[^)]+\.(?:woff|ttf)\) format\(\"(?:woff|truetype)\"\)", "", css)
    return css


def json_seguro(obj):
    texto = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    # "<" não pode fechar o <script>; o caractere de substituição (U+FFFD), que a apostila usa
    # para mostrar acento quebrado, vai escapado para o arquivo não parecer UTF-8 corrompido.
    return texto.replace("<", "\\u003c").replace("\ufffd", "\\ufffd")


def main():
    dados = {
        "apostila": ler("APOSTILA.md"),
        "glossario": ler_glossario(),
        "quizzes": ler_quizzes(),
        "provas": ler_provas(),
        "projetos": ler_projetos(),
        "gabaritos": ler_gabaritos(),
        "arquivos": ler_arquivos(),
        "repo": REPO,
    }
    html = (SITE / "src" / "template.html").read_text(encoding="utf-8")
    pecas = {
        "/*FONTES*/": fonte_css(),
        "/*KATEX_CSS*/": katex_css(),
        "/*ESTILO*/": (SITE / "src" / "style.css").read_text(encoding="utf-8"),
        "/*DADOS*/": json_seguro(dados),
        "/*MARKED*/": (SITE / "vendor" / "marked.umd.js").read_text(encoding="utf-8"),
        "/*KATEX*/": (SITE / "vendor" / "katex.min.js").read_text(encoding="utf-8"),
        "/*APP*/": (SITE / "src" / "app.js").read_text(encoding="utf-8"),
    }
    faltando = [m for m in pecas if m not in html]
    if faltando:
        sys.exit(f"template.html sem os marcadores {faltando}")
    # Uma passada só: o conteúdo inserido nunca é relido como marcador
    padrao = re.compile("|".join(re.escape(m) for m in pecas))
    html = padrao.sub(lambda m: pecas[m.group(0)], html)
    saida = SITE / "index.html"
    saida.write_text(html, encoding="utf-8", newline="\n")
    n_caps, cerca = 0, None
    for linha in dados["apostila"].split("\n"):
        f = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", linha)
        if f:
            if not cerca:
                cerca = f.group(1)
            elif f.group(1)[0] == cerca[0] and len(f.group(1)) >= len(cerca) and not f.group(2).strip():
                cerca = None
        elif not cerca and re.match(r"^## \d+\.\d+ ", linha):
            n_caps += 1
    n_quiz = sum(len(v) for q in dados["quizzes"] for v in q.get("capitulos", {}).values())
    print(f"OK: {saida.relative_to(RAIZ)} gerado ({saida.stat().st_size // 1024} KB)")
    print(f"    {n_caps} capítulos, {n_quiz} perguntas de quiz, {len(dados['glossario'])} termos, {len(dados['provas'])} prova(s)")
    print(f"    {len(dados['projetos'])} projetos, {len(dados['arquivos'])} arquivos de exercícios e guias")


if __name__ == "__main__":
    main()
