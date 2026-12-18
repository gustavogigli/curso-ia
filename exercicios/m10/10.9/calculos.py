"""Módulo próprio: funções de matemática financeira."""


def juro_real(selic: float, inflacao: float) -> float:
    return ((1 + selic / 100) / (1 + inflacao / 100) - 1) * 100


def valor_futuro(principal: float, taxa: float, periodos: int) -> float:
    return principal * (1 + taxa) ** periodos


print("calculos.py foi carregado; __name__ =", __name__)

if __name__ == "__main__":
    # Só roda quando você executa `python calculos.py`, não quando outro arquivo faz import.
    print("Teste rápido:", round(juro_real(15.0, 5.35), 2))
