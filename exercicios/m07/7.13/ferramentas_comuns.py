"""7.13: as duas ferramentas do mini-agente, escritas uma vez e usadas pelos quatro frameworks.

Reaproveitam o código do agente do 7.3. As funções devolvem texto e levantam erro normal do Python;
cada framework converte o erro em mensagem para o modelo do seu jeito.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.3"))
import agente as base  # noqa: E402

PERGUNTA = "Qual era a meta da Selic em 31/01/2025 e qual era em 31/01/2024? Diga a diferença em pontos percentuais."
SISTEMA = base.SISTEMA


def calculadora(expressao: str) -> str:
    """Calcula uma expressão aritmética, por exemplo '(13.25 + 12.25) / 2'. Use ponto como separador decimal."""
    return base.calculadora(expressao)


def serie_bcb(codigo: int, data_inicial: str, data_final: str) -> str:
    """Busca uma série do SGS do Banco Central. Códigos: 432 = meta Selic (% a.a.), 433 = IPCA mensal (%), 1 = dólar (R$). Datas em dd/mm/aaaa."""
    return base.serie_bcb(codigo, data_inicial, data_final)


def simular_banco_central():
    """Troca o download real por dados fixos. Serve para testar sem rede."""
    dados = {
        ("31/01/2025", "31/01/2025"): [{"data": "31/01/2025", "valor": "13.25"}],
        ("31/01/2024", "31/01/2024"): [{"data": "31/01/2024", "valor": "11.75"}],
    }

    def falso(url: str):
        import urllib.parse as up

        consulta = up.parse_qs(up.urlparse(url).query)
        chave = (consulta["dataInicial"][0], consulta["dataFinal"][0])
        return dados.get(chave, [])

    base.baixar_json = falso
