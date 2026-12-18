import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verificador import aproximado, rodar  # noqa: E402

import tempfile

from exercicios import grafico_barras, grafico_linha, painel


def teste_linha():
    with tempfile.TemporaryDirectory() as pasta:
        destino = Path(pasta) / "l.png"
        fig = grafico_linha([1, 2, 3], [10.5, 11.0, 12.0], "Selic", destino)
        assert destino.exists() and destino.stat().st_size > 1000
        assert fig.axes[0].get_title(loc="left") == "Selic"
        assert fig.axes[0].get_ylabel() != ""


def teste_barras():
    with tempfile.TemporaryDirectory() as pasta:
        destino = Path(pasta) / "b.png"
        fig = grafico_barras(["a", "b", "c"], [0.4, -0.02, 0.5], destino)
        assert destino.exists()
        cores = [tuple(round(c, 2) for c in p.get_facecolor()[:3]) for p in fig.axes[0].patches]
        assert cores[0] != cores[1] and cores[0] == cores[2], cores


def teste_painel():
    with tempfile.TemporaryDirectory() as pasta:
        destino = Path(pasta) / "p.png"
        fig = painel({"Selic": ([1, 2], [10, 11]), "IPCA": ([1, 2], [5, 5.5]), "Juro real": ([1, 2], [4, 5])}, destino)
        assert len(fig.axes) == 3 and destino.exists()
        assert [a.get_title(loc="left") for a in fig.axes] == ["Selic", "IPCA", "Juro real"]


rodar([teste_linha, teste_barras, teste_painel])
