"""Exercícios do capítulo 10.12. Complete as funções e rode: python testar.py"""
import numpy as np


def retornos_simples(precos):
    """Básico: array de preços -> array de retornos simples (um elemento a menos). Sem laço."""
    raise NotImplementedError("complete aqui")


def beta_mqo(X, y):
    """Intermediário: coeficientes de MQO resolvendo (X'X) b = X'y com np.linalg.solve.
    X já inclui a coluna de 1s."""
    raise NotImplementedError("complete aqui")


def r_quadrado(y, y_previsto):
    """Intermediário: R2 = 1 - SQR/SQT."""
    raise NotImplementedError("complete aqui")


def mqo_completo(X, y):
    """Desafio: devolve (beta, erros_padrao, estatisticas_t) com variância clássica
    sigma2 * (X'X)^-1, sigma2 = SQR / (n - k)."""
    raise NotImplementedError("complete aqui")
