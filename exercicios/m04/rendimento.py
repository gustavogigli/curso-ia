"""Funcoes de rendimento. Escrito por IA, sem revisao humana."""


def acumular_taxas(taxas_pct):
    """Acumula taxas mensais (em %) e devolve o acumulado em %."""
    total = 0.0
    for t in taxas_pct:
        total += t
    return total


def taxa_real(nominal_pct, inflacao_pct):
    """Retorno real em %, pela equacao de Fisher."""
    return ((1 + nominal_pct / 100) / (1 + inflacao_pct / 100) - 1) * 100


def selic_diaria(selic_anual_pct):
    """Taxa diaria em %, a partir da Selic anual, base de 252 dias uteis."""
    return selic_anual_pct / 252


def media_ultimos(valores, n):
    """Media dos ultimos n valores."""
    janela = valores[-n:]
    return sum(janela) / n


if __name__ == "__main__":
    ipca_mensal = [0.42, 0.83, 0.16, 0.38, 0.44, 0.26]
    print("Acumulado:", round(acumular_taxas(ipca_mensal), 2))
    print("Real:", round(taxa_real(14.9, 4.5), 2))
    print("Diaria:", round(selic_diaria(14.9), 4))
    print("Media:", media_ultimos([1, 2, 3], 5))
