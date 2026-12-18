# Capítulo 8.10: LLM como juiz de fidelidade e relevância (Haiku 5.5)
# Precisa de metricas.py na mesma pasta.
# Teste local (sem chave):  python juiz.py
# Com a API de verdade:     python juiz.py --api
import json
import sys
from types import SimpleNamespace

from metricas import PROMPT_JUIZ

MODELO = "claude-haiku-5-5"
PRECO_ENTRADA = 0.10
PRECO_SAIDA = 0.50

PERGUNTA = "O que o Comitê decidiu sobre a Selic em março?"
TRECHOS = "<trecho id=1>Em março, o Comitê reduziu a Selic em 0,25 ponto percentual, para 14,75% a.a.</trecho>"
# Resposta com uma afirmação que os trechos NÃO sustentam (a segunda)
RESPOSTA = "O Comitê reduziu a Selic para 14,75% a.a. Também afirmou que a inflação de 2027 ficará em 3%."


def julgar(client, pergunta, trechos, resposta):
    prompt = PROMPT_JUIZ.format(pergunta=pergunta, trechos=trechos, resposta=resposta)
    r = client.messages.create(
        model=MODELO,
        max_tokens=1024,
        thinking={"type": "disabled"},
        messages=[{"role": "user", "content": prompt}],
    )
    texto = "".join(b.text for b in r.content if b.type == "text")
    inicio, fim = texto.find("{"), texto.rfind("}")  # tolera texto em volta do JSON
    nota = json.loads(texto[inicio : fim + 1])
    custo = (r.usage.input_tokens * PRECO_ENTRADA + r.usage.output_tokens * PRECO_SAIDA) / 1_000_000
    return nota, custo


def cliente_de_mentira():
    resposta = SimpleNamespace(
        content=[
            SimpleNamespace(
                type="text",
                text='{"fidelidade": 0.5, "relevancia": 0.9, "motivo": "A segunda afirmação não está nos trechos."}',
            )
        ],
        usage=SimpleNamespace(input_tokens=230, output_tokens=40),
    )
    return SimpleNamespace(messages=SimpleNamespace(create=lambda **kw: resposta))


if __name__ == "__main__":
    if "--api" in sys.argv:
        import anthropic

        client = anthropic.Anthropic()
    else:
        client = cliente_de_mentira()
    nota, custo = julgar(client, PERGUNTA, TRECHOS, RESPOSTA)
    print(nota)
    print(f"custo do julgamento: US$ {custo:.6f}")
