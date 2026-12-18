"""Exercícios do capítulo 10.8. Complete as funções e rode: python testar.py"""
import csv
import json
from pathlib import Path


def ler_pontos(caminho):
    """Básico: lê um JSON do SGS (utf-8) e devolve lista de (data_texto, valor_float)."""
    raise NotImplementedError("complete aqui")


def salvar_csv_br(pontos, caminho):
    """Intermediário: grava CSV para o Excel brasileiro: separador ';', vírgula decimal,
    codificação utf-8-sig, cabeçalho 'data;valor'."""
    raise NotImplementedError("complete aqui")


def registrar_custo(caminho, modelo, tokens_entrada, tokens_saida):
    """Desafio: acrescenta UMA linha JSON ao arquivo .jsonl com
    {"modelo", "custo_usd"}; o custo usa Haiku 5.5 (US$ 0,10 e US$ 0,50 por milhão), 6 casas."""
    raise NotImplementedError("complete aqui")


def somar_custos(caminho):
    """Desafio: soma o custo_usd de todas as linhas do .jsonl (0.0 se o arquivo não existir)."""
    raise NotImplementedError("complete aqui")
