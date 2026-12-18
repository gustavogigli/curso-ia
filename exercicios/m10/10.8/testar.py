import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verificador import aproximado, rodar  # noqa: E402

import tempfile

from exercicios import ler_pontos, registrar_custo, salvar_csv_br, somar_custos

DADOS = Path(__file__).resolve().parent.parent / "dados"


def teste_ler_pontos():
    pontos = ler_pontos(DADOS / "ipca_433_amostra.json")
    assert len(pontos) == 18 and pontos[0] == ("01/01/2024", 0.42), pontos[0]


def teste_salvar_csv_br():
    with tempfile.TemporaryDirectory() as pasta:
        destino = Path(pasta) / "x.csv"
        salvar_csv_br([("01/01/2024", 0.42)], destino)
        texto = destino.read_text(encoding="utf-8-sig")
        assert texto.splitlines() == ["data;valor", "01/01/2024;0,42"], texto.splitlines()
        assert destino.read_bytes().startswith(b"\xef\xbb\xbf"), "faltou o BOM do utf-8-sig"


def teste_custos():
    with tempfile.TemporaryDirectory() as pasta:
        log = Path(pasta) / "log.jsonl"
        assert somar_custos(log) == 0.0
        registrar_custo(log, "claude-haiku-5-5", 2000, 300)
        registrar_custo(log, "claude-haiku-5-5", 1500, 250)
        assert len(log.read_text(encoding="utf-8").splitlines()) == 2
        assert aproximado(somar_custos(log), 0.000625, 1e-9), somar_custos(log)


rodar([teste_ler_pontos, teste_salvar_csv_br, teste_custos])
