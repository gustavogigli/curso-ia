# Capítulo 10.13: o que mudou no pandas 3. Rode com: python pandas3.py
import pandas as pd

# 1) Texto agora é dtype "str" (antes era "object")
s = pd.Series(["PETR4", "VALE3", None])
print(s.dtype, "| ausente:", s.isna().tolist())
print(pd.DataFrame({"ticker": ["A", "B"]})["ticker"].dtype)

# 2) Copy-on-write: um objeto derivado nunca altera o original
df = pd.DataFrame({"ticker": ["PETR4", "VALE3"], "preco": [38.0, 62.0]})
copia = df["preco"]            # parece uma "vista", mas se comporta como cópia
copia.iloc[0] = 999.0
print(df["preco"].tolist())    # o original NÃO mudou

# 3) Atribuição encadeada deixou de funcionar (e o aviso SettingWithCopyWarning sumiu)
df[df["preco"] > 50]["preco"] = 0.0
print(df["preco"].tolist())

# O jeito certo: um único .loc
df.loc[df["preco"] > 50, "preco"] = 0.0
print(df["preco"].tolist())

# 4) Datas: a resolução é inferida (antes era sempre nanossegundos)
print(pd.to_datetime(["2025-06-19"]).dtype)
print(pd.to_datetime("19/06/2025", format="%d/%m/%Y"))
