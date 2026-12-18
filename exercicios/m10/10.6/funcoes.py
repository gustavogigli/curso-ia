# Capítulo 10.6: funções. Rode com: python funcoes.py


def juro_real(selic: float, inflacao: float) -> float:
    """Juro real pela equação de Fisher, em % ao ano."""
    return ((1 + selic / 100) / (1 + inflacao / 100) - 1) * 100


def vpl(taxa: float, fluxos: list[float]) -> float:
    """Valor presente líquido. fluxos[0] ocorre hoje (t=0)."""
    return sum(f / (1 + taxa) ** t for t, f in enumerate(fluxos))


def resumo(valores, casas=2, *, em_percentual=False):
    """Média e extremos. `casas` tem padrão; `em_percentual` só vale por nome."""
    media = sum(valores) / len(valores)
    sufixo = "%" if em_percentual else ""
    return f"média {media:.{casas}f}{sufixo}, mín {min(valores):.{casas}f}, máx {max(valores):.{casas}f}"


def estatisticas(valores):
    """Devolve vários valores de uma vez (na verdade, uma tupla)."""
    return min(valores), max(valores), sum(valores) / len(valores)


def somar_tudo(*numeros, **opcoes):
    """*numeros vira tupla; **opcoes vira dicionário."""
    total = sum(numeros)
    return round(total, opcoes.get("casas", 2))


print(juro_real(15.0, 5.35))
print(vpl(0.10, [-1000, 300, 400, 500]))
print(resumo([0.42, 0.83, 0.16]))
print(resumo([0.42, 0.83, 0.16], 1, em_percentual=True))
menor, maior, media = estatisticas([3, 9, 6])
print(menor, maior, media)
print(somar_tudo(1.234, 2.345, 3.456, casas=1))

# Argumentos por nome: a ordem deixa de importar
print(juro_real(inflacao=5.35, selic=15.0))

# Desempacotar um dicionário nos argumentos (o `**extras` do agente no 7.3)
parametros = {"selic": 15.0, "inflacao": 5.35}
print(juro_real(**parametros))

# Funções são valores: passe uma função para outra
acoes = [("PETR4", 38.42), ("VALE3", 62.10), ("ITUB4", 33.05)]
print(sorted(acoes, key=lambda par: par[1]))


# Armadilha: argumento padrão mutável
def adicionar_errado(item, lista=[]):
    lista.append(item)
    return lista


print(adicionar_errado("a"), adicionar_errado("b"))


def adicionar_certo(item, lista=None):
    if lista is None:
        lista = []
    lista.append(item)
    return lista


print(adicionar_certo("a"), adicionar_certo("b"))

# Escopo: o que nasce dentro da função morre nela
taxa = 0.10


def desconto(valor):
    taxa = 0.50          # outra variável, local
    return valor * (1 - taxa)


print(desconto(100), taxa)
