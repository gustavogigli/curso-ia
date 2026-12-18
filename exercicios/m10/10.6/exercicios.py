"""Exercícios do capítulo 10.6. Complete as funções e rode: python testar.py"""


def vpl(taxa, fluxos):
    """Básico: valor presente líquido; fluxos[0] é hoje. vpl(0.10, [-1000, 1100]) -> 0.0."""
    raise NotImplementedError("complete aqui")


def media_movel(valores, janela=3):
    """Intermediário: média móvel simples. Devolve só as janelas completas.
    media_movel([1, 2, 3, 4], 2) -> [1.5, 2.5, 3.5]."""
    raise NotImplementedError("complete aqui")


def aplicar(funcao, valores, **opcoes):
    """Intermediário: chama funcao(v, **opcoes) para cada v e devolve a lista de resultados."""
    raise NotImplementedError("complete aqui")


def tir(fluxos, baixo=-0.99, alto=10.0):
    """Desafio: taxa interna de retorno pelo método da bisseção (use a sua função vpl).
    Devolve a taxa com erro menor que 1e-6. tir([-1000, 1100]) -> 0.10."""
    raise NotImplementedError("complete aqui")
