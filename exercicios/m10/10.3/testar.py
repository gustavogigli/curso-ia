import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verificador import aproximado, rodar  # noqa: E402

from exercicios import data_iso, formatar_brl, primeiro_numero, tabela


def teste_formatar_brl():
    assert formatar_brl(1234567.891) == "R$ 1.234.567,89", formatar_brl(1234567.891)
    assert formatar_brl(0.5) == "R$ 0,50"


def teste_data_iso():
    assert data_iso("19/06/2025") == "2025-06-19"


def teste_primeiro_numero():
    assert primeiro_numero("elevar a Selic em 0,25 ponto percentual") == 0.25
    assert primeiro_numero("sem números aqui") is None


def teste_tabela():
    esperado = "PETR4    38.42\nVALE3    62.10"
    assert tabela([("PETR4", 38.42), ("VALE3", 62.1)]) == esperado, repr(tabela([("PETR4", 38.42), ("VALE3", 62.1)]))


rodar([teste_formatar_brl, teste_data_iso, teste_primeiro_numero, teste_tabela])
