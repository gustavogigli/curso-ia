"""Carrega a base 'default of credit card clients' (UCI) ou, se não houver internet, uma base sintética no mesmo formato."""
from pathlib import Path
import urllib.request
import zipfile
import numpy as np
import pandas as pd

URL = "https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip"
PASTA = Path("dados")
COLUNAS = (["LIMIT_BAL", "SEX", "EDUCATION", "MARRIAGE", "AGE", "PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"]
           + [f"BILL_AMT{i}" for i in range(1, 7)] + [f"PAY_AMT{i}" for i in range(1, 7)] + ["default"])


def baixar_uci():
    PASTA.mkdir(exist_ok=True)
    zip_path = PASTA / "uci_credito.zip"
    if not zip_path.exists():
        urllib.request.urlretrieve(URL, zip_path)
    with zipfile.ZipFile(zip_path) as z:
        arq = [n for n in z.namelist() if n.lower().endswith((".xls", ".xlsx"))][0]
        z.extract(arq, PASTA)
    bruto = pd.read_excel(PASTA / arq, header=1)          # a linha 0 do arquivo traz X1..X23; os nomes estão na linha 1
    bruto = bruto.iloc[:, 1:]                             # descarta a coluna ID
    bruto.columns = COLUNAS                               # nomes padronizados pela posição
    return bruto


def sintetica(n=30000, seed=0):
    rng = np.random.default_rng(seed)
    risco = rng.normal(0, 1, n)                           # fator latente de risco
    idade = np.clip(rng.gamma(9, 4, n) + 18, 21, 75).round()
    limite = (np.exp(rng.normal(11.4, 0.9, n)) / 10000).round() * 10000
    limite = np.clip(limite, 10000, 800000)
    d = pd.DataFrame({
        "LIMIT_BAL": limite,
        "SEX": rng.choice([1, 2], n, p=[0.4, 0.6]),
        "EDUCATION": rng.choice([1, 2, 3, 4], n, p=[0.35, 0.47, 0.16, 0.02]),
        "MARRIAGE": rng.choice([1, 2, 3], n, p=[0.46, 0.53, 0.01]),
        "AGE": idade,
    })
    base = np.clip(np.round(-0.6 + 0.9 * risco + rng.normal(0, 0.8, n)), -2, 8)
    for i, col in enumerate(["PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"]):
        d[col] = np.clip(np.round(base * (0.9 ** i) + rng.normal(0, 0.6, n)), -2, 8)
    uso = np.clip(rng.beta(2, 3, n) + 0.08 * risco, 0, 1.3)
    for i in range(1, 7):
        d[f"BILL_AMT{i}"] = (limite * np.clip(uso + rng.normal(0, 0.05, n), 0, 1.4)).round()
        d[f"PAY_AMT{i}"] = (d[f"BILL_AMT{i}"].clip(lower=0) * rng.beta(1.2, 6, n) * np.exp(-0.3 * risco)).round()
    z = (-1.65 + 0.9 * risco - 0.15 * (d["EDUCATION"] == 1) - 0.2 * np.log(limite / 140000)
         + 1.4 * (d["PAY_0"] >= 2) + 1.0 * ((d["PAY_0"] >= 1) & (d["BILL_AMT1"] > 0.8 * limite)))
    d["default"] = rng.binomial(1, 1 / (1 + np.exp(-z)))
    return d


def carregar():
    """Devolve (DataFrame, origem)."""
    try:
        return baixar_uci(), "UCI (dados reais)"
    except Exception as erro:                              # sem internet, sem xlrd, formato mudou...
        print("Não consegui carregar a base real:", type(erro).__name__, erro)
        return sintetica(), "sintética (mesmo formato)"
