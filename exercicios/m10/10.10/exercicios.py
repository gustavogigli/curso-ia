"""Exercícios do capítulo 10.10. Complete as classes e rode: python testar.py"""
from dataclasses import dataclass


@dataclass
class Posicao:
    """Básico: dataclass com ticker (str), quantidade (int) e preco_medio (float).
    Adicione a propriedade `valor_de_custo` = quantidade * preco_medio."""
    pass  # complete aqui


class Carteira:
    """Intermediário: guarda posições por ticker.
    - adicionar(ticker, quantidade, preco): cria a posição ou, se já existe, soma a quantidade
      e recalcula o preço médio ponderado.
    - valor_de_custo(): soma dos valores de custo.
    - tickers(): lista ordenada dos tickers."""

    def __init__(self):
        raise NotImplementedError("complete aqui")

    def adicionar(self, ticker, quantidade, preco):
        raise NotImplementedError("complete aqui")

    def valor_de_custo(self):
        raise NotImplementedError("complete aqui")

    def tickers(self):
        raise NotImplementedError("complete aqui")


class SaldoInsuficiente(Exception):
    """Exceção própria, usada pela Conta."""


class Conta:
    """Desafio: conta com saldo. depositar(valor) soma; sacar(valor) subtrai ou levanta
    SaldoInsuficiente (e não altera o saldo). Valores <= 0 levantam ValueError.
    O atributo `extrato` guarda tuplas ('deposito'|'saque', valor)."""

    def __init__(self, saldo=0.0):
        raise NotImplementedError("complete aqui")

    def depositar(self, valor):
        raise NotImplementedError("complete aqui")

    def sacar(self, valor):
        raise NotImplementedError("complete aqui")
