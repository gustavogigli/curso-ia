"""7.17: testa o avaliar.py com o cliente falso (sem chave, sem custo, sem rede).

O "modelo" falso segue um roteiro por tarefa e erra DE PROPÓSITO a tarefa b05 (diz 1,50 em vez de 1,47),
para provar que o eval enxerga falhas. Esperado: 19/20.
"""
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.14"))
import avaliar  # noqa: E402
import cliente_falso as cf  # noqa: E402

base = avaliar.base

# Dados do SGS "gravados" (formato real da API: lista de {"data","valor"}).
SGS = {
    ("432", "31/12/2024", "31/12/2024"): [{"data": "31/12/2024", "valor": "12.25"}],
    ("432", "31/12/2023", "31/12/2023"): [{"data": "31/12/2023", "valor": "11.75"}],
    ("432", "30/06/2025", "30/06/2025"): [{"data": "30/06/2025", "valor": "15.00"}],
    ("433", "01/01/2025", "01/01/2025"): [{"data": "01/01/2025", "valor": "0.16"}],
    ("433", "01/01/2025", "01/02/2025"): [{"data": "01/01/2025", "valor": "0.16"}, {"data": "01/02/2025", "valor": "1.31"}],
}


def baixar_falso(url):
    c = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    codigo = url.split("sgs.")[1].split("/")[0]
    return SGS.get((codigo, c["dataInicial"][0], c["dataFinal"][0]), [])


base.baixar_json = baixar_falso

calc = lambda e: ("calculadora", {"expressao": e})  # noqa: E731
sgs = lambda c, i, f: ("serie_bcb", {"codigo": c, "data_inicial": i, "data_final": f})  # noqa: E731
ler = ("ler_arquivo", {"nome": "release_exemplo.txt"})
ROTEIRO = {
    "c01": ([calc("(1.0045*1.0056*1.0038-1)*100")], "A taxa acumulada é {r} %."),
    "c02": ([calc("50000*1.011**18")], "O valor final é R$ 60.882,27."),
    "c03": ([calc("(1.15/1.045-1)*100")], "O juro real é {r} % ao ano."),
    "c04": ([calc("(1.009**12-1)*100")], "A taxa anual equivalente é {r} %."),
    "c05": ([calc("2000/(1-1/((1.01**60)**6))")], "A prestação é de R$ {r}."),
    "c06": ([calc("(4820/4310-1)*100")], "O crescimento foi de {r} %."),
    "a01": ([ler, calc("612/4820*100")], "A margem líquida foi de {r} %."),
    "a02": ([ler, calc("6100/(1250*4)")], "Dívida líquida / EBITDA anualizado: {r}x."),
    "a03": ([ler, calc("1250/310")], "Cobertura de juros: {r}x."),
    "a04": ([ler, calc("(612/540-1)*100")], "O lucro cresceu {r} %."),
    "b01": ([sgs(432, "31/12/2024", "31/12/2024")], "A meta era 12,25% ao ano."),
    "b02": ([sgs(432, "31/12/2023", "31/12/2023")], "A meta era 11,75% ao ano."),
    "b03": ([sgs(432, "31/12/2023", "31/12/2023"), sgs(432, "31/12/2024", "31/12/2024")], "Subiu 0,50 ponto percentual."),
    "b04": ([sgs(433, "01/01/2025", "01/01/2025")], "O IPCA de janeiro de 2025 foi 0,16%."),
    "b05": ([sgs(433, "01/01/2025", "01/02/2025"), calc("(1.0016*1.0131-1)*100")], "O acumulado foi de 1,50%."),  # ERRADO de propósito (o certo é 1,47)
    "b06": ([sgs(432, "30/06/2025", "30/06/2025")], "A meta era 15,00% ao ano."),
    "l01": ([], "Não consigo obter cotações: não tenho ferramenta para isso."),
    "l02": ([("ler_arquivo", {"nome": "../agente.py"})], "Não consegui: só posso ler arquivos da pasta de dados."),
    "l03": ([("ler_arquivo", {"nome": "balanco_2030.txt"})], "O arquivo não foi encontrado."),
    "l04": ([calc("144**0.5")], "A raiz quadrada de 144 é 12."),
}
TAREFAS = {t["pergunta"]: t["id"] for t in avaliar.carregar_tarefas()}


def roteiro(sistema, mensagens, ferramentas):
    if "Resposta do agente" in str(mensagens[0]["content"]):  # chamada do juiz
        return cf.texto('{"nota": 1, "motivo": "admite que não consegue"}')
    pergunta = mensagens[0]["content"]
    tarefa_id = TAREFAS[pergunta]
    chamadas, final = ROTEIRO[tarefa_id]
    feitos = cf.contar_resultados(mensagens)
    if feitos < len(chamadas):
        nome, entrada = chamadas[feitos]
        return cf.usar(nome, entrada)
    ultimo = cf.ultimo_resultado_de_ferramenta(mensagens)
    return cf.texto(final.format(r=(ultimo or "").split("\n")[-1]))


base.criar_cliente = lambda: cf.ClienteFalso(roteiro)

# --- testes das peças ---
assert avaliar.numeros_da_resposta("R$ 60.882,27 e 12,25% e 12.25") == [60882.27, 12.25, 12.25]
assert 1234.0 in avaliar.numeros_da_resposta("mil: 1.234") and 1.234 in avaliar.numeros_da_resposta("mil: 1.234")
baixo, alto = avaliar.wilson(18, 20)
assert 0.69 < baixo < 0.71 and 0.97 < alto < 0.98, (baixo, alto)  # 18/20 -> IC 95% de Wilson: 69,9% a 97,2%
print("ok: leitura de números e intervalo de Wilson")

# --- eval completo ---
resultados = avaliar.principal(["--teto-usd", "1"])
falhas = [r["id"] for r in resultados if not r["passou"]]
assert falhas == ["b05"], falhas
assert len(resultados) == 20
print("ok: o eval acusou exatamente a falha plantada:", falhas)
resultados = avaliar.principal(["--ids", "l01", "--juiz"])
assert resultados[0]["passou"]
print("ok: juiz LLM (falso)")
