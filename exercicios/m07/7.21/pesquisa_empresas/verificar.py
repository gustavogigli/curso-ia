"""Verificador de "aterramento": todo número do relatório veio de algum lugar rastreável?

Um número do relatório é aceito se aparece (dentro de uma tolerância de arredondamento) em:
  1. um dado registrado com registrar_dado (e esse dado tem uma fonte que apareceu na busca);
  2. a saída de uma conta da calculadora;
  3. a saída da série do Banco Central.
Números que não precisam de fonte: anos (1990 a 2100), rótulos como 3T26, códigos de série (432, 433) e
tudo que está nas seções "Fontes" e "Limites".
"""
import re

SECOES_OBRIGATORIAS = ["## Resumo", "## Indicadores", "## Contexto macro", "## Fontes", "## Limites"]
CODIGOS_DE_SERIE = {1.0, 432.0, 433.0, 24363.0}
PADRAO_NUMERO = re.compile(r"(?<![\w/.-])(\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:[.,]\d+)?)(?![\w/-])")


def leituras(texto: str) -> list:
    """Para cada número do texto, a lista de leituras possíveis. '4.820' pode ser 4820 (milhar) ou 4,82 (decimal)."""
    saida = []
    for achado in PADRAO_NUMERO.findall(texto):
        if re.fullmatch(r"\d{1,3}(?:\.\d{3})+(?:,\d+)?", achado):
            opcoes = [float(achado.replace(".", "").replace(",", "."))]
            if "," not in achado and achado.count(".") == 1:
                opcoes.append(float(achado))
            saida.append(opcoes)
        else:
            saida.append([float(achado.replace(",", "."))])
    return saida


def numeros(texto: str) -> list:
    """Todas as leituras de todos os números, numa lista só."""
    return [n for opcoes in leituras(texto) for n in opcoes]


def parte_do_relatorio(markdown: str, nome: str) -> str:
    achado = re.search(rf"^## {re.escape(nome)}\s*$(.*?)(?=^## |\Z)", markdown, re.M | re.S)
    return achado.group(1) if achado else ""


def sem_isentos(markdown: str) -> str:
    """Tira as seções Fontes e Limites e as linhas de título; o que sobra precisa de rastro."""
    corpo = markdown
    for nome in ("Fontes", "Limites"):
        corpo = corpo.replace(parte_do_relatorio(markdown, nome), "")
    return "\n".join(l for l in corpo.splitlines() if not l.startswith("#"))


def conjunto_permitido(dados: list, saidas_numericas: list) -> list:
    permitidos = [float(d["valor"]) for d in dados]
    for saida in saidas_numericas:
        permitidos += numeros(saida)
        permitidos += [float(n) for n in re.findall(r"-?\d+\.\d+|-?\d+", saida)]
    return permitidos


def confere(n: float, permitidos: list) -> bool:
    return any(abs(n - p) <= max(0.011, abs(p) * 0.005) for p in permitidos)


def verificar(resultado: dict) -> dict:
    """Recebe o dicionário devolvido por agente.pesquisar. Devolve um relatório de problemas (lista vazia = passou)."""
    markdown = resultado.get("relatorio") or ""
    problemas = []
    if not markdown:
        return {"passou": False, "problemas": ["nenhum relatório foi salvo"], "numeros_sem_origem": []}
    for secao in SECOES_OBRIGATORIAS:
        if secao not in markdown:
            problemas.append(f"falta a seção '{secao}'")
    permitidos = conjunto_permitido(resultado["dados"], resultado["saidas_numericas"])
    sem_origem = []
    for opcoes in leituras(sem_isentos(markdown)):
        if any(1990 <= n <= 2100 or n in CODIGOS_DE_SERIE or confere(n, permitidos) for n in opcoes):
            continue  # basta UMA leitura do número ter origem
        sem_origem.append(opcoes[0])
    if sem_origem:
        problemas.append(f"{len(sem_origem)} número(s) sem origem rastreável: {sorted(set(sem_origem))}")
    buscadas = set(resultado.get("urls_buscadas", []))
    for d in resultado["dados"]:
        if d["fonte"] not in buscadas:
            problemas.append(f"a fonte de '{d['nome']}' ({d['fonte']}) não apareceu nos resultados da busca")
    if "investimento" not in parte_do_relatorio(markdown, "Limites").lower():
        problemas.append("a seção Limites não avisa que não é recomendação de investimento")
    return {"passou": not problemas, "problemas": problemas, "numeros_sem_origem": sorted(set(sem_origem))}
