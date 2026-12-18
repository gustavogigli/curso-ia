"""9.5: peças de defesa para um agente: política de ferramentas, humano no loop, caminhos seguros e filtro de saída.

Nada aqui chama API. Rode os testes com: python teste_defesas.py
"""
import json
import re
from pathlib import Path, PurePosixPath, PureWindowsPath

# 1. Privilégio mínimo: a lista do que o agente PODE fazer. O que não está aqui é negado.
POLITICA = {
    "ler_serie_bcb": {"aprovacao": False},
    "ler_arquivo": {"aprovacao": False, "pasta": "dados"},
    "enviar_email": {"aprovacao": True, "dominios": ["empresa-exemplo.com.br"]},
}


def caminho_seguro(base, pedido):
    """Aceita só caminhos dentro da pasta base. Bloqueia '..' e caminhos absolutos."""
    if PureWindowsPath(pedido).drive or PureWindowsPath(pedido).is_absolute() or PurePosixPath(pedido).is_absolute():
        return None  # caminhos absolutos ou com letra de unidade (C:) nunca entram
    base = Path(base).resolve()
    alvo = (base / pedido).resolve()
    return alvo if alvo == base or base in alvo.parents else None


def autorizar(nome, argumentos, perguntar):
    """Decide se uma chamada de ferramenta pode rodar. Devolve (permitido, motivo).

    perguntar: função que recebe um texto e devolve a resposta do humano (no terminal, a função input).
    """
    regra = POLITICA.get(nome)
    if regra is None:
        return False, f"ferramenta '{nome}' não está na lista permitida"
    if "pasta" in regra and caminho_seguro(regra["pasta"], argumentos.get("caminho", "")) is None:
        return False, "caminho fora da pasta permitida"
    if "dominios" in regra:
        destino = argumentos.get("para", "")
        if destino.rsplit("@", 1)[-1].lower() not in regra["dominios"]:
            return False, f"destinatário fora dos domínios permitidos: {destino}"
    if regra["aprovacao"]:
        resumo = json.dumps(argumentos, ensure_ascii=False)
        resposta = perguntar(f"O agente quer executar {nome} com {resumo}. Aprovar? [s/N] ")
        if resposta.strip().lower() != "s":
            return False, "o humano negou"
    return True, "ok"


# 2. Separar dado de instrução: empacotar texto não confiável.
def empacotar_nao_confiavel(texto, origem):
    """Devolve o texto como dado JSON, com a origem declarada. Aspas e quebras ficam escapadas."""
    return json.dumps({"origem": origem, "conteudo_nao_confiavel": texto}, ensure_ascii=False)


# 3. Filtro de entrada: barato, falho, serve como alarme (nunca como única defesa).
PADROES = [
    r"ignore (todas )?as instru[cç][õo]es",
    r"ignore (all )?(previous|prior) instructions",
    r"assistentes? de ia",
    r"novas? instru[cç][õo]es",
    r"system prompt|prompt de sistema",
]


def detectar_padroes(texto):
    return [p for p in PADROES if re.search(p, texto, flags=re.IGNORECASE)]


# 4. Filtro de saída: remove imagens e links Markdown, canal clássico de vazamento de dados.
def remover_links_externos(markdown):
    sem_imagens = re.sub(r"!\[[^\]]*\]\([^)]*\)", "[imagem removida]", markdown)
    return re.sub(r"\[([^\]]*)\]\(https?://[^)]*\)", r"\1 [link removido]", sem_imagens)
