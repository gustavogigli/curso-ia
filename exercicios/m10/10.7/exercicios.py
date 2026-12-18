"""Exercícios do capítulo 10.7. Complete as funções e rode: python testar.py"""
import time


def converter_float_br(texto):
    """Básico: '13,75' -> 13.75. Se não for número, levante ValueError com a mensagem
    "valor inválido: 'abc'" (repr do texto)."""
    raise NotImplementedError("complete aqui")


def ler_serie_segura(pontos):
    """Intermediário: recebe pontos do SGS e devolve (validos, erros). Cada ponto bom vira
    (data, float); cada ponto ruim (sem chave, ou valor não numérico) vira uma string com o motivo.
    Nunca levanta exceção."""
    raise NotImplementedError("complete aqui")


def com_retentativas(funcao, tentativas=3, espera=0.0):
    """Desafio: chama funcao(); se levantar ConnectionError, espera `espera` segundos (dobrando a
    cada falha) e tenta de novo, até `tentativas`. Na última falha, deixe o erro subir.
    Outros tipos de erro NÃO devem ser repetidos."""
    raise NotImplementedError("complete aqui")
