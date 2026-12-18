"""Gera as amostras DIDÁTICAS (aproximadas, não oficiais) no formato real da API do Banco Central (SGS)
e da API de agregados do IBGE. Para dados de verdade, use os scripts do capítulo 10.13."""
import json
from datetime import date, timedelta
from pathlib import Path

pasta = Path(__file__).resolve().parent

# Série 432 (meta Selic): um ponto por dia útil; "data" dd/mm/aaaa e "valor" como TEXTO.
mudancas = [
    (date(2024, 1, 1), 11.75), (date(2024, 2, 1), 11.25), (date(2024, 3, 21), 10.75),
    (date(2024, 5, 9), 10.50), (date(2024, 9, 19), 10.75), (date(2024, 11, 7), 11.25),
    (date(2024, 12, 12), 12.25), (date(2025, 1, 30), 13.25), (date(2025, 3, 20), 14.25),
    (date(2025, 5, 8), 14.75), (date(2025, 6, 19), 15.00),
]
selic = []
dia = date(2024, 1, 1)
while dia <= date(2025, 6, 30):
    if dia.weekday() < 5:
        valor = [v for d, v in mudancas if d <= dia][-1]
        selic.append({"data": dia.strftime("%d/%m/%Y"), "valor": f"{valor:.2f}"})
    dia += timedelta(days=1)
(pasta / "selic_432_amostra.json").write_text(json.dumps(selic, ensure_ascii=False), encoding="utf-8")

# Série 433 (IPCA, variação mensal %): um ponto por mês, no dia 1.
ipca = [0.42, 0.83, 0.16, 0.38, 0.46, 0.21, 0.38, -0.02, 0.44, 0.56, 0.39, 0.52,
        0.16, 1.31, 0.56, 0.43, 0.26, 0.24]
pontos, ano, mes = [], 2024, 1
for v in ipca:
    pontos.append({"data": f"01/{mes:02d}/{ano}", "valor": f"{v:.2f}"})
    mes += 1
    if mes == 13:
        mes, ano = 1, ano + 1
(pasta / "ipca_433_amostra.json").write_text(json.dumps(pontos, ensure_ascii=False), encoding="utf-8")

# IBGE: tabela 1737 (IPCA), variável 63 (variação mensal). Formato da API v3 de agregados.
serie = {f"{2024 + (i // 12)}{(i % 12) + 1:02d}": f"{v:.2f}" for i, v in enumerate(ipca)}
ibge = [{
    "id": "63", "variavel": "IPCA - Variação mensal", "unidade": "%",
    "resultados": [{"classificacoes": [], "series": [{
        "localidade": {"id": "1", "nivel": {"id": "N1", "nome": "Brasil"}, "nome": "Brasil"},
        "serie": serie}]}],
}]
(pasta / "ibge_1737_63_amostra.json").write_text(json.dumps(ibge, ensure_ascii=False), encoding="utf-8")
print(len(selic), len(pontos))
