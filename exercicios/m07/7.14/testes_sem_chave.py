"""7.14: testa o multiagente.py com o cliente falso (sem chave, sem custo)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.3"))
import agente as base  # noqa: E402
import cliente_falso as cf  # noqa: E402
import multiagente  # noqa: E402

ARQUIVO = (base.PASTA_PERMITIDA / "release_exemplo.txt").read_text(encoding="utf-8")


def roteiro(sistema, mensagens, ferramentas):
    """Um 'modelo' que se comporta de acordo com o papel descrito no sistema."""
    nomes = [f["name"] for f in ferramentas]
    resultado = cf.ultimo_resultado_de_ferramenta(mensagens)
    feitos = cf.contar_resultados(mensagens)
    if "extrai números" in sistema:
        if resultado is None:
            return cf.usar("ler_arquivo", {"nome": "release_exemplo.txt"})
        return cf.texto("receita 3T26: 4820; receita 3T25: 4310; lucro 3T26: 612; divida liquida: 6100; EBITDA: 1250; desp fin: 310")
    if "calcula indicadores" in sistema:
        contas = ["612/4820*100", "(4820/4310-1)*100", "6100/(1250*4)", "1250/310"]
        if feitos < len(contas):
            return cf.usar("calculadora", {"expressao": contas[feitos]})
        return cf.texto("margem 12.70; crescimento 11.83; alavancagem 1.22; cobertura 4.03")
    if "analista de crédito" in sistema:
        return cf.texto("Margem líquida 12,70%, receita +11,83%, dívida líquida/EBITDA 1,22x, cobertura de juros 4,03x. Empresa confortável.")
    # agente único (sistema do 7.3): faz tudo
    contas = ["612/4820*100", "(4820/4310-1)*100", "6100/(1250*4)", "1250/310"]
    if feitos == 0:
        return cf.usar("ler_arquivo", {"nome": "release_exemplo.txt"})
    if feitos <= len(contas):
        return cf.usar("calculadora", {"expressao": contas[feitos - 1]})
    return cf.texto("Margem líquida 12,70%; receita +11,83%; alavancagem 1,22x; cobertura 4,03x. Confortável.")


base.criar_cliente = lambda: cf.ClienteFalso(roteiro)

um = multiagente.rodar_um_agente()
tres = multiagente.rodar_tres_agentes()
assert all(multiagente.avaliar(um["texto"]).values()), multiagente.avaliar(um["texto"])
assert all(multiagente.avaliar(tres["texto"]).values()), multiagente.avaliar(tres["texto"])
assert multiagente.avaliar("Margem 20%") == {k: False for k in multiagente.GABARITO}
print(f"1 agente : {um['chamadas_ao_modelo']} chamadas, US$ {um['custo']:.6f}")
print(f"3 agentes: {tres['chamadas_ao_modelo']} chamadas, US$ {tres['custo']:.6f}")
assert tres["chamadas_ao_modelo"] > um["chamadas_ao_modelo"] - 1
print("ok")
