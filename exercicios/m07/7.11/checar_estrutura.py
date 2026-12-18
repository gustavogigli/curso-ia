"""7.11: confere a estrutura de uma skill e de um subagente (sem API, sem custo).

Uso: python checar_estrutura.py   (rode dentro da pasta 7.11)
"""
from pathlib import Path

PASTA = Path(__file__).resolve().parent / ".claude"


def ler_frontmatter(caminho):
    linhas = caminho.read_text(encoding="utf-8").splitlines()
    if not linhas or linhas[0] != "---":
        return None
    campos = {}
    for linha in linhas[1:]:
        if linha == "---":
            return campos
        if ":" in linha:
            chave, _, valor = linha.partition(":")
            campos[chave.strip()] = valor.strip()
    return None  # nunca fechou o bloco


def conferir(caminho, obrigatorios):
    campos = ler_frontmatter(caminho)
    if campos is None:
        print(f"ERRO  {caminho.name}: o arquivo precisa começar com --- e fechar o bloco com ---")
        return
    faltam = [c for c in obrigatorios if c not in campos]
    if faltam:
        print(f"ERRO  {caminho.name}: faltam os campos {faltam}")
        return
    tamanho = len(campos.get("description", ""))
    print(f"ok    {caminho.parent.name}/{caminho.name}: name={campos['name']!r}, description com {tamanho} caracteres")


for skill in PASTA.glob("skills/*/SKILL.md"):
    conferir(skill, ["name", "description"])
for sub in PASTA.glob("agents/*.md"):
    conferir(sub, ["name", "description"])
