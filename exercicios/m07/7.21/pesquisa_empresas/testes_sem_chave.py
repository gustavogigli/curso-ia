"""Testes do agente de pesquisa de empresas, sem chave e sem rede (usa o cliente falso)."""
import shutil
import tempfile
from pathlib import Path

import agente
import cliente_falso as cf
import ferramentas as ft
import verificar

# Isola os arquivos gerados: relatórios e trajetórias vão para uma pasta temporária.
TMP = Path(tempfile.mkdtemp())
ft.PASTA_RELATORIOS = TMP / "relatorios"
agente.AQUI = TMP
# Banco Central falso: devolve a Selic de exemplo sem usar a internet.
ft.baixar_json = lambda url: [{"data": "09/12/2026", "valor": "14.50"}, {"data": "10/12/2026", "valor": "14.50"}]


def rodar(relatorio=cf.RELATORIO_BOM, **kwargs):
    cliente = cf.ClienteFalso(cf.roteiro(relatorio))
    resultado = agente.pesquisar("MODL3", cliente=cliente, verboso=False, **kwargs)
    return resultado, cliente


# 1. Fluxo completo: pause_turn, quatro tipos de ferramenta, relatório salvo.
r, cliente = rodar()
assert r["parada"] == "end_turn", r["parada"]
assert r["passos"] == 5 and r["buscas"] == 1
assert [c[0] for c in r["chamadas"]].count("registrar_dado") == 5
assert Path(r["relatorio_arquivo"]).exists()
assert r["urls_buscadas"] == [cf.URL_RI]
print("ok: fluxo completo (pause_turn, registrar, calcular, BC, salvar)")

# 2. A requisição tem a forma certa.
primeiro = cliente.pedidos[0]
assert primeiro["tools"][0]["type"] == "web_search_20260209" and primeiro["tools"][0]["max_uses"] == 5
assert primeiro["cache_control"] == {"type": "ephemeral"}
assert "temperature" not in primeiro
assert all(p["messages"][0]["role"] == "user" for p in cliente.pedidos)
assert cliente.pedidos[1]["messages"][-1]["role"] == "assistant"  # depois do pause_turn, a conversa volta como estava
print("ok: requisição (busca na web, cache, histórico começa com user, pause_turn devolvido)")

# 3. Custo: tokens + buscas. Conta feita à mão para o passo 1: (900*0,10 + 60*0,50)/1e6 + 1 busca * US$ 0,01.
esperado = (900 * 0.10 + 60 * 0.50) / 1e6 + 0.01
assert abs(r["por_passo"][0]["custo"] - esperado) < 1e-9, r["por_passo"][0]
assert r["custo"] > 0.01
print(f"ok: custo do passo 1 = US$ {r['por_passo'][0]['custo']:.6f} (a busca custa mais de 80 vezes o que os tokens dele custam)")

# 4. Relatório bom passa no verificador.
v = verificar.verificar(r)
assert v["passou"], v
print("ok: verificador aprova o relatório fundamentado")

# 5. Relatório com número inventado é reprovado.
r2, _ = rodar(cf.RELATORIO_INVENTADO)
v2 = verificar.verificar(r2)
assert not v2["passou"] and 900.0 in v2["numeros_sem_origem"], v2
print("ok: verificador reprova o número inventado:", v2["problemas"][0])

# 6. Fonte que não apareceu na busca é reprovada.
r3, _ = rodar()
r3["dados"][0]["fonte"] = "https://site-inventado.example/x"
assert any("não apareceu" in p for p in verificar.verificar(r3)["problemas"])
print("ok: fonte fora da busca é detectada")

# 7. Teto de custo: com teto de US$ 0,005 o loop para depois do primeiro passo (a busca sozinha custa US$ 0,01).
r4, _ = rodar(teto_usd=0.005)
assert r4["parada"] == "teto_usd" and r4["passos"] == 1, (r4["parada"], r4["passos"])
print("ok: teto de custo para o agente")

# 8. Ferramentas isoladas: relatório com ticker inválido, calculadora segura, erro vira texto.
s = ft.Sessao()
assert s.executar("calculadora", {"expressao": "__import__('os')"}).startswith("Erro:")
assert s.executar("salvar_relatorio", {"ticker": "../x", "markdown": "a"}).startswith("Erro:")
assert s.executar("calculadora", {"expressao": "1250 / 310"}) == "4.032258"
print("ok: ferramentas seguras (sem eval, sem caminho livre)")

shutil.rmtree(TMP, ignore_errors=True)
print("todos os testes passaram")
