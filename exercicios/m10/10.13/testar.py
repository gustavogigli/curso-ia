import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verificador import aproximado, rodar  # noqa: E402

import numpy as np

from exercicios import acumulado_12m, carregar_sgs, media_por_ano, meses_de_juro_real_alto

DADOS = Path(__file__).resolve().parent.parent / "dados"


def teste_carregar():
    ipca = carregar_sgs(DADOS / "ipca_433_amostra.json")
    assert len(ipca) == 18 and ipca.dtype == "float64"
    assert str(ipca.index.dtype).startswith("datetime64")
    assert ipca.iloc[1] == 0.83


def teste_media_por_ano():
    ipca = carregar_sgs(DADOS / "ipca_433_amostra.json")
    m = media_por_ano(ipca)
    assert list(m.index) == [2024, 2025]
    assert aproximado(float(m[2025]), 0.49, 0.005)


def teste_acumulado_12m():
    ipca = carregar_sgs(DADOS / "ipca_433_amostra.json")
    ac = acumulado_12m(ipca)
    assert ac.iloc[:11].isna().all()
    assert aproximado(float(ac.iloc[-1]), 5.35, 0.005), ac.iloc[-1]


def teste_juro_real_alto():
    selic = carregar_sgs(DADOS / "selic_432_amostra.json")
    ipca = carregar_sgs(DADOS / "ipca_433_amostra.json")
    assert meses_de_juro_real_alto(selic, ipca, 8.0) == 5, meses_de_juro_real_alto(selic, ipca, 8.0)


rodar([teste_carregar, teste_media_por_ano, teste_acumulado_12m, teste_juro_real_alto])
