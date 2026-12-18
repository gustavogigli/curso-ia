import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verificador import aproximado, rodar  # noqa: E402

import typing

import exercicios as ex


def teste_retorno():
    dicas = typing.get_type_hints(ex.retorno)
    assert dicas == {"preco_inicial": float, "preco_final": float, "return": float}, dicas
    assert aproximado(ex.retorno(100, 110), 0.10)


def teste_maior_alta():
    dicas = typing.get_type_hints(ex.maior_alta)
    assert dicas == {"retornos": list[float], "return": float | None}, dicas
    assert ex.maior_alta([]) is None and ex.maior_alta([0.1, 0.3]) == 0.3


def teste_ordem_e_resumo():
    Ordem = ex.Ordem  # falha com AttributeError se ainda não existir
    campos = typing.get_type_hints(Ordem)
    assert campos["ticker"] is str and campos["quantidade"] is int
    assert typing.get_args(campos["lado"]) == ("compra", "venda"), campos["lado"]
    dicas = typing.get_type_hints(ex.resumo_ordens)
    assert dicas == {"ordens": list[Ordem], "return": dict[str, int]}, dicas
    ordens = [Ordem("PETR4", 100, "compra"), Ordem("PETR4", 30, "venda"), Ordem("VALE3", 10, "compra")]
    assert ex.resumo_ordens(ordens) == {"PETR4": 70, "VALE3": 10}


rodar([teste_retorno, teste_maior_alta, teste_ordem_e_resumo])
