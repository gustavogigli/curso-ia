"""7.5: testa a conferência de respostas e as três versões SEM chamar a API (cliente falso)."""
from types import SimpleNamespace as NS

import comparar

assert comparar.acertou("O lucro cresceu 13,3%.", ["13.3"])  # vírgula decimal vira ponto
assert not comparar.acertou("O lucro cresceu 12%.", ["13.3"])
print("acertou(): ok")


class MensagensFalsas:
    def __init__(self):
        self.chamadas = []

    def create(self, **argumentos):
        self.chamadas.append(argumentos.get("tool_choice"))
        return NS(content=[NS(type="text", text="Cresceu 13,3%.")], stop_reason="end_turn",
                  usage=NS(input_tokens=1200, output_tokens=300))


falso = MensagensFalsas()
comparar.agente.criar_cliente = lambda: NS(messages=falso)

for nome, funcao in comparar.VERSOES.items():
    falso.chamadas.clear()
    resposta, custo = funcao("pergunta de teste")
    print(f"{nome:14} chamadas={len(falso.chamadas)} custo=US$ {custo:.5f}")
    assert "13,3" in resposta
assert falso.chamadas[-1] == {"type": "none"}  # a revisão proíbe ferramentas
print("ok")
