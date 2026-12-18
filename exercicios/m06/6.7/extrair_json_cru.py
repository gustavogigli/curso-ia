"""6.7: o mesmo da extração, mas com o schema JSON escrito à mão (sem Pydantic)."""
import json

import anthropic

client = anthropic.Anthropic()

schema = {
    "type": "object",
    "properties": {
        "selic_anterior": {"type": "number"},
        "selic_nova": {"type": "number"},
        "decisao": {"type": "string", "enum": ["alta", "manutencao", "corte"]},
        "unanimidade": {"type": "boolean"},
        "justificativa": {"type": "string"},
    },
    "required": ["selic_anterior", "selic_nova", "decisao", "unanimidade", "justificativa"],
    "additionalProperties": False,
}

texto = (
    "O Copom decidiu, por unanimidade, manter a taxa Selic em 14,50% a.a. "
    "(exemplo fictício). A inflação de serviços segue pressionada."
)

resposta = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=2048,
    messages=[{"role": "user", "content": "Extraia a decisão do Copom:\n" + texto}],
    output_config={"format": {"type": "json_schema", "schema": schema}},
)

texto_json = next(b.text for b in resposta.content if b.type == "text")
dados = json.loads(texto_json)
print(dados)
print("decisão:", dados["decisao"].lower())
