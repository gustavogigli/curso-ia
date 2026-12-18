# Capítulo 10.10: classes e objetos. Rode com: python classes.py
from dataclasses import dataclass, field


class Titulo:
    """Um título de renda fixa com juros compostos."""

    def __init__(self, nome: str, principal: float, taxa_anual: float):
        self.nome = nome
        self.principal = principal
        self.taxa_anual = taxa_anual

    def valor_em(self, anos: float) -> float:
        return self.principal * (1 + self.taxa_anual) ** anos

    def __repr__(self) -> str:
        return f"Titulo({self.nome!r}, {self.principal}, {self.taxa_anual})"


tesouro = Titulo("Tesouro Selic", 10_000, 0.15)
print(tesouro)
print(round(tesouro.valor_em(2), 2))
print(tesouro.nome, tesouro.taxa_anual)

# Cada objeto tem os seus dados
cdb = Titulo("CDB", 5_000, 0.12)
cdb.principal += 1_000
print(cdb.principal, tesouro.principal)


# Herança: um tipo mais específico reaproveita o geral
class TituloIsento(Titulo):
    """LCI/LCA: sem imposto de renda. Os demais pagam IR sobre o ganho."""

    def liquido_em(self, anos: float, ir: float = 0.0) -> float:
        bruto = self.valor_em(anos)
        ganho = bruto - self.principal
        return bruto - ganho * ir


lci = TituloIsento("LCI", 10_000, 0.10)
print(round(lci.liquido_em(1), 2), isinstance(lci, Titulo))


# dataclass: a forma curta para classes que são, sobretudo, dados
@dataclass
class Posicao:
    ticker: str
    quantidade: int
    preco_medio: float
    historico: list[float] = field(default_factory=list)

    @property
    def custo(self) -> float:
        return self.quantidade * self.preco_medio

    def comprar(self, qtd: int, preco: float) -> None:
        total = self.custo + qtd * preco
        self.quantidade += qtd
        self.preco_medio = total / self.quantidade
        self.historico.append(preco)


p = Posicao("PETR4", 100, 30.0)
p.comprar(100, 40.0)
print(p)
print(p.custo, round(p.preco_medio, 2))
print(p == Posicao("PETR4", 200, 35.0, [40.0]))


# Objetos que você já usou: tudo é objeto
texto = "selic"
print(type(texto), texto.upper(), type([]).__name__)
print(hasattr(texto, "upper"), callable(texto.upper))
