import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verificador import aproximado, rodar  # noqa: E402

from exercicios import com_retentativas, converter_float_br, ler_serie_segura


def teste_converter():
    assert converter_float_br("13,75") == 13.75
    try:
        converter_float_br("abc")
    except ValueError as erro:
        assert str(erro) == "valor inválido: 'abc'", str(erro)
    else:
        raise AssertionError("deveria levantar ValueError")


def teste_ler_serie_segura():
    pontos = [{"data": "01/01/2025", "valor": "0.16"}, {"data": "01/02/2025"},
              {"data": "01/03/2025", "valor": "x"}, {"data": "01/04/2025", "valor": "0.43"}]
    validos, erros = ler_serie_segura(pontos)
    assert validos == [("01/01/2025", 0.16), ("01/04/2025", 0.43)], validos
    assert len(erros) == 2, erros


def teste_retentativas_sucesso():
    chamadas = []

    def instavel():
        chamadas.append(1)
        if len(chamadas) < 3:
            raise ConnectionError("rede")
        return "ok"

    assert com_retentativas(instavel, tentativas=3) == "ok"
    assert len(chamadas) == 3


def teste_retentativas_esgota():
    def sempre():
        raise ConnectionError("rede")

    try:
        com_retentativas(sempre, tentativas=2)
    except ConnectionError:
        pass
    else:
        raise AssertionError("deveria deixar o erro subir")


def teste_nao_repete_outros_erros():
    chamadas = []

    def ruim():
        chamadas.append(1)
        raise ValueError("bug")

    try:
        com_retentativas(ruim, tentativas=3)
    except ValueError:
        pass
    assert len(chamadas) == 1, "ValueError não deve ser repetido"


rodar([teste_converter, teste_ler_serie_segura, teste_retentativas_sucesso, teste_retentativas_esgota, teste_nao_repete_outros_erros])
