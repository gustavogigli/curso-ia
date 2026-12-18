# Capítulo 8.9: Agentic RAG: o modelo decide o que buscar, e quantas vezes
# Precisa de busca_hibrida.py e embedding_falso.py (capítulos 8.6 e 8.3) na mesma pasta.
# Teste local (sem chave):  python rag_agentico.py
# Com a API de verdade:     python rag_agentico.py --api
import sys
from types import SimpleNamespace

from busca_hibrida import bm25, ranking

MODELO = "claude-haiku-5-5"
PRECO_ENTRADA = 0.10
PRECO_SAIDA = 0.50

# ATENÇÃO: trechos FICTÍCIOS, escritos só para testar o código (não são atas reais).
TRECHOS = [
    "Reunião de dezembro de 2025: o Comitê decidiu manter a Selic em 15,00% a.a.",
    "Reunião de janeiro de 2026: o Comitê manteve a Selic em 15,00% a.a. e sinalizou cautela.",
    "Reunião de março de 2026: o Comitê iniciou o ciclo de cortes e reduziu a Selic para 14,75% a.a.",
    "A inflação de serviços segue pressionada pelo mercado de trabalho aquecido.",
    "O hiato do produto permanece positivo, segundo a estimativa do Comitê.",
]

FERRAMENTAS = [
    {
        "name": "buscar_atas",
        "description": (
            "Busca trechos das atas do Copom. Use palavras-chave curtas, como "
            "'Selic março 2026'. Chame várias vezes se a pergunta tiver várias partes."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "consulta": {"type": "string", "description": "Palavras-chave da busca"},
                "quantidade": {"type": "integer", "description": "Trechos a devolver (1 a 5)"},
            },
            "required": ["consulta"],
        },
    }
]

SISTEMA = (
    "Você responde perguntas sobre as atas do Copom usando a ferramenta buscar_atas. "
    "Responda só com o que os trechos sustentam e cite a reunião. "
    "Se não achar, diga que não encontrou."
)


def buscar_atas(consulta, quantidade=3):
    pontos = bm25(consulta, TRECHOS)
    melhores = [i for i in ranking(pontos)[: min(max(quantidade, 1), 5)] if pontos[i] > 0]
    if not melhores:
        return "Nenhum trecho encontrado."
    return "\n".join(f"[{i}] {TRECHOS[i]}" for i in melhores)


def agente(client, pergunta, max_voltas=6):
    mensagens = [{"role": "user", "content": pergunta}]
    entrada = saida = buscas = 0
    for _ in range(max_voltas):
        r = client.messages.create(
            model=MODELO,
            max_tokens=2048,
            system=SISTEMA,
            tools=FERRAMENTAS,
            messages=mensagens,
        )
        entrada += r.usage.input_tokens
        saida += r.usage.output_tokens
        if r.stop_reason != "tool_use":
            texto = "".join(b.text for b in r.content if b.type == "text")
            return texto, buscas, entrada, saida
        mensagens.append({"role": "assistant", "content": r.content})
        resultados = []
        for bloco in r.content:
            if bloco.type == "tool_use":
                buscas += 1
                achados = buscar_atas(**bloco.input)
                resultados.append(
                    {"type": "tool_result", "tool_use_id": bloco.id, "content": achados}
                )
        mensagens.append({"role": "user", "content": resultados})
    return "Parei: limite de voltas.", buscas, entrada, saida


def cliente_de_mentira():
    # duas respostas prontas: 1) pede uma busca; 2) responde com o resultado
    pedido = SimpleNamespace(
        stop_reason="tool_use",
        content=[
            SimpleNamespace(
                type="tool_use", id="toolu_1", name="buscar_atas",
                input={"consulta": "Selic março 2026"},
            )
        ],
        usage=SimpleNamespace(input_tokens=450, output_tokens=40),
    )
    final = SimpleNamespace(
        stop_reason="end_turn",
        content=[SimpleNamespace(type="text", text="Em março de 2026 a Selic caiu para 14,75% a.a.")],
        usage=SimpleNamespace(input_tokens=560, output_tokens=30),
    )
    fila = [pedido, final]
    mensagens_vistas = []

    def create(**kwargs):
        mensagens_vistas.append(len(kwargs["messages"]))
        return fila.pop(0)

    return SimpleNamespace(messages=SimpleNamespace(create=create)), mensagens_vistas


if __name__ == "__main__":
    print(buscar_atas("Selic março 2026"))
    print()
    pergunta = "Qual foi a decisão do Copom sobre a Selic em março de 2026?"
    if "--api" in sys.argv:
        import anthropic

        client, vistas = anthropic.Anthropic(), None
    else:
        client, vistas = cliente_de_mentira()
    texto, buscas, ent, sai = agente(client, pergunta)
    print("resposta:", texto)
    print(f"buscas: {buscas} | tokens: {ent} entrada, {sai} saída")
    print(f"custo: US$ {(ent * PRECO_ENTRADA + sai * PRECO_SAIDA) / 1_000_000:.6f}")
    if vistas:
        print("mensagens enviadas em cada volta:", vistas)
