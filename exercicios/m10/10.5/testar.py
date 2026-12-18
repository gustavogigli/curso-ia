import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verificador import aproximado, rodar  # noqa: E402

from exercicios import leitura_juro_real, meses_para_dobrar, primeiro_acima, saldos_com_aporte


def teste_leitura():
    assert leitura_juro_real(9.16) == "muito restritivo"
    assert leitura_juro_real(5) == "restritivo"
    assert leitura_juro_real(2) == "neutro ou expansionista"


def teste_meses_para_dobrar():
    assert meses_para_dobrar(0.01) == 70
    assert meses_para_dobrar(0.02) == 36


def teste_primeiro_acima():
    assert primeiro_acima([1, 5, 9, 12], 8) == 2
    assert primeiro_acima([1, 2], 8) is None


def teste_saldos_com_aporte():
    assert saldos_com_aporte(100, 0.01, 2) == [101.0, 203.01], saldos_com_aporte(100, 0.01, 2)
    assert len(saldos_com_aporte(100, 0.01, 12)) == 12


rodar([teste_leitura, teste_meses_para_dobrar, teste_primeiro_acima, teste_saldos_com_aporte])
