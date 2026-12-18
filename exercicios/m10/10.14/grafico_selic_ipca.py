"""Capítulo 10.14: gráfico de Selic e IPCA em 12 meses. Rode com: python grafico_selic_ipca.py

Lê ../10.13/juro_real.csv (gerado pelo script bcb_ibge.py do capítulo 10.13).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")                      # sem janela: só grava o arquivo (no Windows, tire esta linha para usar plt.show())
import matplotlib.pyplot as plt
import pandas as pd

AZUL, LARANJA, CINZA = "#257de0", "#f47230", "#666666"

pasta = Path(__file__).resolve().parent
df = pd.read_csv(pasta.parent / "10.13" / "juro_real.csv", index_col="data", parse_dates=True)
print(df.index.dtype, df.shape)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6), sharex=True, height_ratios=[2, 1])

# Painel de cima: duas séries na MESMA unidade (% ao ano), um só eixo
ax1.plot(df.index, df["selic"], color=AZUL, linewidth=2)
ax1.plot(df.index, df["ipca_12m"], color=LARANJA, linewidth=2)   # os 11 primeiros são NaN: o matplotlib pula
ax1.text(df.index[-1], df["selic"].iloc[-1] + 0.4, "Selic (meta)", color=AZUL, ha="right", fontsize=10)
ax1.text(df.index[-1], df["ipca_12m"].iloc[-1] + 0.4, "IPCA 12 meses", color=LARANJA, ha="right", fontsize=10)
ax1.set_ylabel("% ao ano")
ax1.set_title("Selic e inflação (amostra didática)", loc="left")
ax1.grid(axis="y", color="#e5e5e5")

# Painel de baixo: juro real ex-post
ax2.fill_between(df.index, df["juro_real"], color=AZUL, alpha=0.25)
ax2.plot(df.index, df["juro_real"], color=AZUL, linewidth=2)
ax2.set_ylabel("juro real, % a.a.")
ax2.grid(axis="y", color="#e5e5e5")

for ax in (ax1, ax2):
    ax.spines[["top", "right"]].set_visible(False)

fig.autofmt_xdate()
fig.tight_layout()
fig.savefig(pasta / "selic_ipca.png", dpi=150)
print("gráfico salvo em", (pasta / "selic_ipca.png").name)
