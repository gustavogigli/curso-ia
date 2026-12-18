# Capítulo 10.2: variáveis e tipos. Rode com: python tipos.py
from decimal import Decimal

ticker = "PETR4"          # str
preco = 38.42             # float
quantidade = 200          # int
em_alta = True            # bool
dividendo = None          # NoneType: "ainda sem valor"

for nome, valor in [("ticker", ticker), ("preco", preco), ("quantidade", quantidade),
                    ("em_alta", em_alta), ("dividendo", dividendo)]:
    print(f"{nome:12} {valor!r:10} {type(valor).__name__}")

posicao = preco * quantidade
print("Posição:", posicao)

# Divisão: / dá float, // dá o quociente inteiro, % dá o resto
print(17 / 5, 17 // 5, 17 % 5)

# O problema do float
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))

# Juros compostos: R$ 1.000 a 1% ao mês por 12 meses
saldo = 1000 * (1 + 0.01) ** 12
print(round(saldo, 2))

# Conversão de tipos
print(int("42") + 1, float("13.75"), str(5.35) + "%")
print(int(3.99), round(3.99), bool(0), bool("0"))

# Mutável x imutável: duas variáveis, um objeto
a = [1, 2]
b = a
b.append(3)
print(a, a is b)
