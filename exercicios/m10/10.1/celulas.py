# Capítulo 10.1: um script dividido em "células" para o VS Code (Jupyter).
# Cada linha "# %%" abre uma célula. Clique em "Run Cell" acima dela, ou use Shift+Enter.

# %%
principal = 1000.0
taxa_mensal = 0.01

# %%
saldo = principal * (1 + taxa_mensal) ** 12
saldo

# %%
print(f"Saldo depois de 12 meses: R$ {saldo:.2f}")
