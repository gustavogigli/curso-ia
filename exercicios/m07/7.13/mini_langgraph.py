"""7.13: o mini-agente em LangGraph 1.x (grafo explícito: estado, nós e arestas).

pip install langgraph langchain-anthropic   (precisa de ANTHROPIC_API_KEY para rodar de verdade)
Custo de uma execução com o Haiku 5.5: cerca de US$ 0,001.
"""
from typing import Annotated, TypedDict

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

import ferramentas_comuns as comuns


class Estado(TypedDict):
    # add_messages: cada nó devolve mensagens NOVAS e o LangGraph as acrescenta à lista.
    messages: Annotated[list, add_messages]


def construir_grafo(modelo):
    ferramentas = [tool(comuns.calculadora), tool(comuns.serie_bcb)]
    modelo_com_ferramentas = modelo.bind_tools(ferramentas)

    def no_modelo(estado: Estado):
        resposta = modelo_com_ferramentas.invoke([SystemMessage(comuns.SISTEMA)] + estado["messages"])
        return {"messages": [resposta]}

    grafo = StateGraph(Estado)
    grafo.add_node("modelo", no_modelo)
    grafo.add_node("ferramentas", ToolNode(ferramentas, handle_tool_errors=True))
    grafo.add_edge(START, "modelo")
    grafo.add_conditional_edges("modelo", tools_condition, {"tools": "ferramentas", END: END})
    grafo.add_edge("ferramentas", "modelo")
    return grafo.compile()


def rodar(pergunta: str, modelo=None) -> str:
    modelo = modelo or ChatAnthropic(model="claude-haiku-5-5", max_tokens=2048)
    app = construir_grafo(modelo)
    final = app.invoke({"messages": [HumanMessage(pergunta)]}, {"recursion_limit": 12})
    ultima = final["messages"][-1]
    uso = sum((m.usage_metadata or {}).get("input_tokens", 0) for m in final["messages"] if hasattr(m, "usage_metadata"))
    saida = sum((m.usage_metadata or {}).get("output_tokens", 0) for m in final["messages"] if hasattr(m, "usage_metadata"))
    custo = (uso * 0.10 + saida * 0.50) / 1_000_000
    print(f"[langgraph] entrada={uso} saída={saida} custo estimado=US$ {custo:.6f}")
    return ultima.content if isinstance(ultima.content, str) else "".join(b.get("text", "") for b in ultima.content)


if __name__ == "__main__":
    print(rodar(comuns.PERGUNTA))
