# Capítulo 10.5: if, for, while. Rode com: python fluxo.py

# if / elif / else: classificar o juro real
juro_real = 9.16
if juro_real > 8:
    leitura = "muito restritivo"
elif juro_real > 4:
    leitura = "restritivo"
else:
    leitura = "neutro ou expansionista"
print(f"Juro real {juro_real}%: {leitura}")

# for sobre uma lista, com acumulador
retornos = [0.021, -0.013, 0.034, 0.008]       # retornos mensais de um fundo
patrimonio = 1000.0
for r in retornos:
    patrimonio *= 1 + r
print(f"Patrimônio final: {patrimonio:.2f}")

# range(início, fim, passo): o fim NÃO entra
for ano in range(1, 4):
    print(f"ano {ano}: {1000 * 1.1 ** ano:.2f}")

# for com continue e break
saldos = [120.0, -30.0, 80.0, -500.0, 60.0]
for i, s in enumerate(saldos):
    if s > 0:
        continue
    print("primeiro saldo negativo no índice", i)
    break

# while: quantos meses para dobrar o dinheiro a 1% ao mês?
saldo, meses = 1000.0, 0
while saldo < 2000:
    saldo *= 1.01
    meses += 1
print(f"Dobrou em {meses} meses (a regra dos 72 estima {72 / 1:.0f})")

# for ... else: o else roda se não houve break
for preco in [30.1, 32.5, 35.0]:
    if preco > 40:
        print("passou de 40")
        break
else:
    print("nunca passou de 40")

# compreensão com condição e operador ternário
precos = [30.1, 42.0, 35.0, 51.3]
caros = [p for p in precos if p > 40]
rotulos = ["caro" if p > 40 else "barato" for p in precos]
print(caros, rotulos)

# o padrão do agente (7.3): tentar até N vezes
tentativa = 0
while tentativa < 3:
    tentativa += 1
    print("tentativa", tentativa)
