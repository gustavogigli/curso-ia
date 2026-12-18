import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verificador import aproximado, rodar  # noqa: E402

from decimal import Decimal

from exercicios import percentual_para_float, soma_exata, taxa_real, valor_futuro


def teste_valor_futuro():
    assert aproximado(valor_futuro(1000, 0.01, 12), 1126.83), "esperava 1126.83"


def teste_taxa_real():
    assert aproximado(taxa_real(15, 5.35), 9.16), "esperava 9.16"


def teste_percentual_para_float():
    assert percentual_para_float("13,75%") == 13.75
    assert percentual_para_float(" 0,25 ") == 0.25


def teste_soma_exata():
    assert soma_exata(["0.10", "0.20"]) == Decimal("0.30"), "com Decimal, 0.10 + 0.20 é 0.30"
    assert isinstance(soma_exata(["1"]), Decimal)


rodar([teste_valor_futuro, teste_taxa_real, teste_percentual_para_float, teste_soma_exata])
