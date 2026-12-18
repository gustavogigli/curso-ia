import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verificador import aproximado, rodar  # noqa: E402

from exercicios import acumulado, agrupar_por_ano, mais_frequentes


def teste_acumulado():
    assert aproximado(acumulado([1.0, 2.0]), 3.02)
    assert acumulado([]) == 0.0


def teste_agrupar_por_ano():
    pontos = [{"data": "01/12/2024", "valor": "0.52"}, {"data": "01/01/2025", "valor": "0.16"},
              {"data": "01/02/2025", "valor": "1.31"}]
    assert agrupar_por_ano(pontos) == {2024: [0.52], 2025: [0.16, 1.31]}


def teste_mais_frequentes():
    texto = "A Selic subiu. A Selic subiu de novo, e a inflação caiu."
    assert mais_frequentes(texto, 2) == [("a", 3), ("selic", 2)], mais_frequentes(texto, 2)


rodar([teste_acumulado, teste_agrupar_por_ano, teste_mais_frequentes])
