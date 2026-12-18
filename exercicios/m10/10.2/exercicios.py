"""Exercícios do capítulo 10.2. Complete as funções e rode: python testar.py"""
from decimal import Decimal


def valor_futuro(principal, taxa, periodos):
    """Básico: principal * (1 + taxa) ** periodos. Ex.: valor_futuro(1000, 0.01, 12) -> 1126.83 (arredondado)."""
    raise NotImplementedError("complete aqui")


def taxa_real(nominal_pct, inflacao_pct):
    """Intermediário: juro real de Fisher, em %, arredondado a 2 casas. taxa_real(15, 5.35) -> 9.16."""
    raise NotImplementedError("complete aqui")


def percentual_para_float(texto):
    """Intermediário: '13,75%' -> 13.75 (troque a vírgula por ponto e tire o %)."""
    raise NotImplementedError("complete aqui")


def soma_exata(valores):
    """Desafio: recebe textos como '0.10' e devolve a soma como Decimal (sem erro de float)."""
    raise NotImplementedError("complete aqui")
