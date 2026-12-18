"""6.7: extrai dados de um comunicado do Copom (texto fictício) em JSON com schema."""
from typing import Literal

import anthropic
from pydantic import BaseModel

PRECO_ENTRADA = 0.10
PRECO_SAIDA = 0.50


class DecisaoCopom(BaseModel):
    selic_anterior: float
    selic_nova: float
    decisao: Literal["alta", "manutencao", "corte"]
    unanimidade: bool
    justificativa: str


# Texto FICTÍCIO, escrito para o curso. Não é um comunicado real do Banco Central.
COMUNICADO = """
Comunicado (exemplo fictício). Em sua reunião, o Copom decidiu, por unanimidade,
reduzir a taxa Selic de 14,50% a.a. para 14,25% a.a. O Comitê avalia que a inflação
de serviços segue elevada, mas as expectativas de IPCA para o ano recuaram e a
atividade econômica desacelera de forma gradual. O Comitê reforça que não hesitará
em retomar o ciclo de alta caso o cenário se deteriore.
"""

client = anthropic.Anthropic()

resposta = client.messages.parse(
    model="claude-haiku-5-5",
    max_tokens=2048,
    messages=[
        {
            "role": "user",
            "content": "Extraia os dados da decisão do Copom no texto abaixo. "
                       "Use ponto como separador decimal e 'justificativa' em uma frase.\n"
                       + COMUNICADO,
        }
    ],
    output_format=DecisaoCopom,
)

if resposta.stop_reason != "end_turn":
    raise SystemExit(f"Resposta incompleta ou recusada: {resposta.stop_reason}")

decisao = resposta.parsed_output
print(decisao)
print("variação em pontos-base:", round((decisao.selic_nova - decisao.selic_anterior) * 100))

uso = resposta.usage
custo = (uso.input_tokens * PRECO_ENTRADA + uso.output_tokens * PRECO_SAIDA) / 1_000_000
print(f"tokens: entrada {uso.input_tokens}, saída {uso.output_tokens}; custo US$ {custo:.6f}")
