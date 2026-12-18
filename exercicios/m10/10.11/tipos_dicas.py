# Capítulo 10.11: type hints. Rode com: python tipos_dicas.py
from dataclasses import dataclass
from typing import Annotated, Literal


def juro_real(selic: float, inflacao: float) -> float:
    return ((1 + selic / 100) / (1 + inflacao / 100) - 1) * 100


def ultimo(valores: list[float]) -> float | None:
    """Devolve o último valor ou None se a lista estiver vazia."""
    return valores[-1] if valores else None


Moeda = Literal["BRL", "USD"]


@dataclass
class Cotacao:
    ticker: str
    preco: float
    moeda: Moeda = "BRL"


def para_dict(c: Cotacao) -> dict[str, str | float]:
    return {"ticker": c.ticker, "preco": c.preco, "moeda": c.moeda}


# Annotated: um tipo com uma etiqueta extra (o servidor MCP do 7.10 usa assim)
Codigo = Annotated[int, "código da série no SGS"]


def descrever(codigo: Codigo) -> str:
    return f"série {codigo}"


def dobro(x: int) -> int:
    return x * 2


print(juro_real(15.0, 5.35))
print(ultimo([]), ultimo([1.0, 2.5]))
print(para_dict(Cotacao("PETR4", 38.42)))
print(descrever(432))
print(juro_real.__annotations__)
print(dobro("ab"))
