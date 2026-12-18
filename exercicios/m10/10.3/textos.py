# Capítulo 10.3: strings e f-strings. Rode com: python textos.py
from datetime import datetime

empresa = "Petrobras"
ticker = "PETR4"
preco = 38.4
lucro = 1234567.891

print(f"{empresa} ({ticker}) fechou a R$ {preco:.2f}")
print(f"Lucro: {lucro:,.2f}")
print(f"Alta de {0.0345:.1%}")
print(f"[{ticker:>8}] [{ticker:<8}] [{ticker:^8}]")
print(f"{preco=}")


def brl(valor: float) -> str:
    """Formata como o Brasil escreve: 1.234.567,89."""
    texto = f"{valor:,.2f}"                       # 1,234,567.89
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


print("R$", brl(lucro))

# Fatiar e métodos
ata = "  O Comitê decidiu, por unanimidade, elevar a taxa Selic em 0,25 ponto percentual.  "
limpo = ata.strip()
print(limpo[:12], "|", limpo[-24:])
print(limpo.lower().count("selic"), limpo.find("Selic"), limpo.startswith("O Comitê"))
palavras = limpo.rstrip(".").split()
print(len(palavras), palavras[:3])
print("-".join(["2025", "06", "19"]))

# Número em formato brasileiro -> float
print(float("13,75".replace(",", ".")))

# Data do Banco Central: texto dd/mm/aaaa -> objeto de data
data = datetime.strptime("19/06/2025", "%d/%m/%Y")
print(data.year, data.month, data.strftime("%Y-%m-%d"))

# Acentos e tamanho
print(len("ação"), "ação".upper(), "ação".encode("utf-8"))
