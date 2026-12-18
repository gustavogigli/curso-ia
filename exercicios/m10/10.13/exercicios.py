"""Exercícios do capítulo 10.13. Complete as funções e rode: python testar.py"""
import json
from pathlib import Path

import numpy as np
import pandas as pd


def carregar_sgs(caminho):
    """Básico: JSON do SGS -> Series float com índice datetime (datas dd/mm/aaaa)."""
    raise NotImplementedError("complete aqui")


def media_por_ano(serie):
    """Intermediário: média da série por ano -> Series com índice de anos (int)."""
    raise NotImplementedError("complete aqui")


def acumulado_12m(variacao_mensal_pct):
    """Intermediário: IPCA acumulado em 12 meses, em %, com rolling. Os 11 primeiros valores são NaN."""
    raise NotImplementedError("complete aqui")


def meses_de_juro_real_alto(selic_diaria, ipca_mensal, limite=8.0):
    """Desafio: devolve o número de meses em que o juro real ex-post (Selic do fim do mês contra
    IPCA 12m) ficou acima do limite (em %). Use resample('MS').last(), concat, acumulado_12m."""
    raise NotImplementedError("complete aqui")
