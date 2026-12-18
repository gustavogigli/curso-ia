"""Capítulo 10.13: carregar séries do Banco Central (SGS) e do IBGE (SIDRA) com pandas.

Funciona com os JSONs de amostra (pasta ../dados) e com a internet (veja baixar_dados.py).
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd


def serie_sgs(pontos: list[dict], nome: str) -> pd.Series:
    """Lista [{"data": "dd/mm/aaaa", "valor": "13.75"}, ...] -> Series com índice de datas."""
    df = pd.DataFrame(pontos)
    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
    df["valor"] = pd.to_numeric(df["valor"])
    return df.set_index("data")["valor"].rename(nome)


def serie_ibge(resposta: list[dict], nome: str) -> pd.Series:
    """Resposta da API de agregados (primeira variável, primeira localidade) -> Series mensal."""
    bruto = resposta[0]["resultados"][0]["series"][0]["serie"]       # {"202401": "0.42", ...}
    s = pd.Series(bruto, dtype="string").astype("float64")
    s.index = pd.to_datetime(s.index, format="%Y%m")
    return s.rename(nome)


def ler_json(caminho: Path):
    return json.loads(caminho.read_text(encoding="utf-8"))


if __name__ == "__main__":
    aqui = Path(__file__).resolve().parent
    if "--real" in sys.argv:           # dados baixados por baixar_dados.py
        dados, sufixo = aqui / "dados_reais", ""
    else:                              # amostra didática que vem com o curso
        dados, sufixo = aqui.parent / "dados", "_amostra"
    selic_d = serie_sgs(ler_json(dados / f"selic_432{sufixo}.json"), "selic")
    ipca_m = serie_sgs(ler_json(dados / f"ipca_433{sufixo}.json"), "ipca_mensal")

    print(selic_d.head(3))
    print(selic_d.dtype, selic_d.index.dtype, len(selic_d))
    print(selic_d.describe().round(2))

    # Selic diária -> mensal (último valor de cada mês), com o índice no dia 1 de cada mês
    selic_m = selic_d.resample("MS").last()
    print(selic_m.tail(4))

    # Juntar as duas séries pelo índice (mês)
    df = pd.concat([selic_m, ipca_m], axis=1)
    print(df.shape, df.columns.tolist())

    # IPCA acumulado em 12 meses: produto dos fatores (1 + v/100) nas últimas 12 linhas
    fator = 1 + df["ipca_mensal"] / 100
    df["ipca_12m"] = (fator.rolling(12).apply(np.prod, raw=True) - 1) * 100

    # Juro real ex-post: (1 + selic) / (1 + inflação 12m) - 1
    df["juro_real"] = ((1 + df["selic"] / 100) / (1 + df["ipca_12m"] / 100) - 1) * 100
    print(df.tail(3).round(2))

    # Agrupar: média por ano
    print(df.groupby(df.index.year)[["selic", "ipca_mensal"]].mean().round(2))

    # Filtrar e ordenar
    print(df.loc[df["ipca_mensal"] > 0.5, ["ipca_mensal"]].sort_values("ipca_mensal", ascending=False))

    # IBGE: mesma informação por outro caminho; confere com o Banco Central
    ibge = serie_ibge(ler_json(dados / f"ibge_1737_63{sufixo}.json"), "ipca_ibge")
    print(ibge.head(2))
    comum = ibge.index.intersection(ipca_m.index)
    print("IBGE e BC iguais:", np.allclose(ibge[comum].to_numpy(), ipca_m[comum].to_numpy()), f"({len(comum)} meses em comum)")

    # Salvar para os próximos capítulos
    destino = aqui / ("juro_real_real.csv" if "--real" in sys.argv else "juro_real.csv")
    df.to_csv(destino, encoding="utf-8")
    print("salvo:", destino.name)
