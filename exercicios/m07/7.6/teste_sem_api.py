"""7.6: testa os dois conjuntos de ferramentas SEM chamar a API."""
import json

import ferramentas_ruins_e_boas as f

assert f.executar_boa("listar_empresas", {}) == "Tickers: MODL3, EXEM4, TESTE3"
assert f.executar_boa("consultar_indicador", {"ticker": "modl3", "indicador": "lucro_liquido", "periodo": "3T26"}).endswith("R$ 612 milhões")
erro = f.executar_boa("consultar_indicador", {"ticker": "XPTO3", "indicador": "ebitda", "periodo": "3T26"})
assert erro.startswith("Erro:") and "MODL3" in erro  # o erro diz como corrigir
print("conjunto bom: ok")

assert json.loads(f.executar_ruim("buscar", {"q": "lucro"})).keys() == f.BASE.keys()  # devolve a base inteira
assert f.executar_ruim("pegar_dados", {"x": "XPTO3"}) == "Erro: KeyError 0"  # erro inútil
print("conjunto ruim: ok")

tokens_ruim = sum(len(json.dumps(t)) for t in f.FERRAMENTAS_RUINS)
tokens_bom = sum(len(json.dumps(t)) for t in f.FERRAMENTAS_BOAS)
print(f"tamanho das definições: ruim={tokens_ruim} caracteres, bom={tokens_bom} caracteres")
assert f.acertou("Foram R$ 8.380 milhões.", ["8380"])
print("ok")
