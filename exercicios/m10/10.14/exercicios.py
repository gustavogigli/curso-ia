"""Exercícios do capítulo 10.14. Complete as funções e rode: python testar.py"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def grafico_linha(datas, valores, titulo, caminho):
    """Básico: gráfico de linha com título e rótulo no eixo y, salvo em `caminho` (PNG).
    Devolve a Figure."""
    raise NotImplementedError("complete aqui")


def grafico_barras(rotulos, valores, caminho):
    """Intermediário: barras verticais; valores negativos em laranja (#f47230), positivos em azul
    (#257de0). Salva em `caminho` e devolve a Figure."""
    raise NotImplementedError("complete aqui")


def painel(series, caminho):
    """Desafio: `series` é {nome: (datas, valores)}. Um subgráfico por série, empilhados,
    com eixo x compartilhado e o nome da série como título de cada um. Salva e devolve a Figure."""
    raise NotImplementedError("complete aqui")
