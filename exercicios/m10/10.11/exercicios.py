"""Exercícios do capítulo 10.11. Acrescente type hints, rode `python testar.py`
e depois `ruff check exercicios.py` e `ruff format exercicios.py`."""


# Básico: anote os dois parâmetros como float e o retorno como float.
def retorno(preco_inicial, preco_final):
    return preco_final / preco_inicial - 1


# Intermediário: anote list[float] -> float | None.
def maior_alta(retornos):
    return max(retornos) if retornos else None


# Desafio: crie a dataclass Ordem (ticker: str, quantidade: int, lado: Literal["compra", "venda"])
# e anote resumo_ordens como list[Ordem] -> dict[str, int]. A lógica já está pronta.
def resumo_ordens(ordens):
    saldo = {}
    for o in ordens:
        sinal = 1 if o.lado == "compra" else -1
        saldo[o.ticker] = saldo.get(o.ticker, 0) + sinal * o.quantidade
    return saldo
