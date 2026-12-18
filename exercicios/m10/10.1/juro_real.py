# Capítulo 10.1: seu primeiro script. Rode com: python juro_real.py
meta_selic = 15.00      # % ao ano
inflacao_12m = 5.35     # % em 12 meses (valor de exemplo)

juro_real = ((1 + meta_selic / 100) / (1 + inflacao_12m / 100) - 1) * 100

print("Meta Selic:", meta_selic)
print("Inflação em 12 meses:", inflacao_12m)
print("Juro real (Fisher):", round(juro_real, 2))
