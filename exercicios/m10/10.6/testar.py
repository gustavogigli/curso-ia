import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verificador import aproximado, rodar  # noqa: E402

from exercicios import aplicar, media_movel, tir, vpl


def teste_vpl():
    assert aproximado(vpl(0.10, [-1000, 1100]), 0.0)
    assert aproximado(vpl(0.10, [-1000, 300, 400, 500]), -21.0368144, 1e-5)


def teste_media_movel():
    assert media_movel([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5]
    assert media_movel([1, 2, 3, 4]) == [2.0, 3.0]


def teste_aplicar():
    assert aplicar(round, [1.234, 2.345], ndigits=1) == [1.2, 2.3]


def teste_tir():
    assert aproximado(tir([-1000, 1100]), 0.10, 1e-5)
    taxa = tir([-1000, 300, 400, 500])
    assert aproximado(vpl(taxa, [-1000, 300, 400, 500]), 0.0, 1e-3)


rodar([teste_vpl, teste_media_movel, teste_aplicar, teste_tir])
