"""Exercícios do capítulo 10.3. Complete as funções e rode: python testar.py"""
from datetime import datetime


def formatar_brl(valor):
    """Básico: 1234567.891 -> 'R$ 1.234.567,89'."""
    raise NotImplementedError("complete aqui")


def data_iso(texto_bcb):
    """Intermediário: '19/06/2025' (formato do Banco Central) -> '2025-06-19'."""
    raise NotImplementedError("complete aqui")


def primeiro_numero(texto):
    """Intermediário: devolve o primeiro número do texto como float, aceitando vírgula decimal.
    'elevar a Selic em 0,25 ponto percentual' -> 0.25. Se não houver número, devolve None."""
    raise NotImplementedError("complete aqui")


def tabela(linhas):
    """Desafio: recebe [(ticker, preco), ...] e devolve um texto com uma linha por item,
    ticker alinhado à esquerda em 6 colunas e preço alinhado à direita em 8, com 2 casas:
    'PETR4    38.42'."""
    raise NotImplementedError("complete aqui")
