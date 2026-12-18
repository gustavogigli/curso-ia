"""7.3: prova que o loop funciona SEM chamar a API. Um cliente falso devolve respostas prontas."""
from types import SimpleNamespace as NS

import agente


def bloco_texto(texto):
    return NS(type="text", text=texto)


def bloco_ferramenta(id_, nome, entrada):
    return NS(type="tool_use", id=id_, name=nome, input=entrada)


def resposta(blocos, parada, entrada=500, saida=60):
    return NS(content=blocos, stop_reason=parada, usage=NS(input_tokens=entrada, output_tokens=saida))


class MensagensFalsas:
    def __init__(self, roteiro):
        self.roteiro = list(roteiro)
        self.chamadas = []

    def create(self, **argumentos):
        self.chamadas.append(len(argumentos["messages"]))
        return self.roteiro.pop(0)


class ClienteFalso:
    def __init__(self, roteiro):
        self.messages = MensagensFalsas(roteiro)


def testar_ferramentas():
    assert agente.executar_ferramenta("calculadora", {"expressao": "(13.25 + 12.25) / 2"}) == "12.75"
    assert agente.executar_ferramenta("calculadora", {"expressao": "2 ** 10"}) == "1024"
    assert agente.executar_ferramenta("calculadora", {"expressao": "__import__('os')"}).startswith("Erro:")
    assert agente.executar_ferramenta("calculadora", {"expressao": "1 / 0"}).startswith("Erro:")
    assert agente.executar_ferramenta("calculadora", {"expressao": "9 ** 9 ** 9"}).startswith("Erro:")
    assert agente.executar_ferramenta("ler_arquivo", {"nome": "../agente.py"}).startswith("Erro:")
    assert "Receita líquida" in agente.executar_ferramenta("ler_arquivo", {"nome": "release_exemplo.txt"})
    assert agente.executar_ferramenta("nao_existe", {}).startswith("Erro:")
    assert agente.executar_ferramenta("serie_bcb", {"codigo": 432, "data_inicial": "2025-01-01", "data_final": "31/01/2025"}).startswith("Erro:")
    print("ferramentas locais: ok")


def testar_serie_com_resposta_salva():
    pontos = [{"data": "29/01/2025", "valor": "12.25"}, {"data": "30/01/2025", "valor": "13.25"}]
    agente.baixar_json = lambda url: pontos  # troca o download por uma resposta de exemplo
    saida = agente.executar_ferramenta(
        "serie_bcb", {"codigo": 432, "data_inicial": "29/01/2025", "data_final": "30/01/2025"}
    )
    assert "30/01/2025: 13.25" in saida, saida
    muitos = [{"data": f"{d:02d}/01/2025", "valor": "1.0"} for d in range(1, 29)] * 3
    assert "Média simples" in agente.formatar_serie(muitos)
    print("serie_bcb com resposta salva: ok")


def testar_loop():
    roteiro = [
        resposta([bloco_texto("Vou calcular."), bloco_ferramenta("toolu_1", "calculadora", {"expressao": "13.25 - 12.25"})], "tool_use"),
        resposta([bloco_texto("A Selic subiu 1,00 ponto percentual.")], "end_turn", entrada=620, saida=40),
    ]
    cliente = ClienteFalso(roteiro)
    agente.criar_cliente = lambda: cliente
    final = agente.rodar_agente("Quanto subiu a Selic em jan/2025?")
    assert final == "A Selic subiu 1,00 ponto percentual."
    assert cliente.messages.chamadas == [1, 3]  # 1 mensagem no passo 1; user + assistant + tool_result no passo 2
    print("loop com cliente falso: ok")


def testar_limite_de_passos():
    sempre = resposta([bloco_ferramenta("toolu_x", "calculadora", {"expressao": "1+1"})], "tool_use")
    agente.criar_cliente = lambda: ClienteFalso([sempre] * 3)
    assert "Parei depois de 3 passos" in agente.rodar_agente("loop", max_passos=3)
    print("limite de passos: ok")


if __name__ == "__main__":
    testar_ferramentas()
    testar_serie_com_resposta_salva()
    testar_loop()
    testar_limite_de_passos()
