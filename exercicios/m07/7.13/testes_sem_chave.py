"""7.13: testa os mini-agentes sem chave: modelos falsos que devolvem respostas no formato de cada biblioteca.

Roda no venv do módulo (Python 3.14): LangGraph, Pydantic AI e OpenAI Agents SDK.
O CrewAI roda à parte, no venv com Python 3.13: python testes_crewai.py
"""
import os

os.environ.setdefault("PYDANTIC_AI_NO_BANNER", "1")  # esconde o banner de propaganda do Pydantic AI
os.environ.setdefault("PYDANTIC_AI_NO_VERSION_CHECK", "1")
import ferramentas_comuns as comuns  # noqa: E402

comuns.simular_banco_central()  # nenhuma chamada de rede


def teste_langgraph():
    from langchain_core.language_models.chat_models import BaseChatModel
    from langchain_core.messages import AIMessage
    from langchain_core.outputs import ChatGeneration, ChatResult

    import mini_langgraph

    class ModeloFalso(BaseChatModel):
        """Responde com roteiro: 2 chamadas de ferramenta em paralelo, depois o texto final."""

        passo: int = 0

        @property
        def _llm_type(self) -> str:
            return "falso"

        def bind_tools(self, tools, **kwargs):
            return self

        def _generate(self, messages, stop=None, run_manager=None, **kwargs):
            self.passo += 1
            if self.passo == 1:
                msg = AIMessage(content="", tool_calls=[
                    {"name": "serie_bcb", "args": {"codigo": 432, "data_inicial": "31/01/2025", "data_final": "31/01/2025"}, "id": "a"},
                    {"name": "serie_bcb", "args": {"codigo": 432, "data_inicial": "31/01/2024", "data_final": "31/01/2024"}, "id": "b"},
                ], usage_metadata={"input_tokens": 700, "output_tokens": 60, "total_tokens": 760})
            else:
                resultados = [m.content for m in messages if m.type == "tool"]
                msg = AIMessage(content=f"Selic: {resultados}. Diferença: 1,5 p.p.",
                                usage_metadata={"input_tokens": 900, "output_tokens": 40, "total_tokens": 940})
            return ChatResult(generations=[ChatGeneration(message=msg)])

    texto = mini_langgraph.rodar(comuns.PERGUNTA, modelo=ModeloFalso())
    assert "13.25" in texto and "11.75" in texto and "1,5" in texto, texto
    print("ok: langgraph")


def teste_pydantic_ai():
    from pydantic_ai.messages import ModelResponse, TextPart, ToolCallPart
    from pydantic_ai.models.function import FunctionModel

    import mini_pydantic_ai

    def roteiro(mensagens, info):
        if len(mensagens) == 1:
            return ModelResponse(parts=[
                ToolCallPart("serie_bcb", {"codigo": 432, "data_inicial": "31/01/2025", "data_final": "31/01/2025"}),
                ToolCallPart("serie_bcb", {"codigo": 432, "data_inicial": "31/01/2024", "data_final": "31/01/2024"}),
            ])
        retornos = [p.content for m in mensagens for p in m.parts if p.part_kind == "tool-return"]
        return ModelResponse(parts=[TextPart(f"Selic: {retornos}. Diferença: 1,5 p.p.")])

    texto = mini_pydantic_ai.rodar(comuns.PERGUNTA, modelo=FunctionModel(roteiro))
    assert "13.25" in texto and "11.75" in texto, texto
    print("ok: pydantic-ai")


def teste_openai_agents_so_monta():
    """Sem chave não há como rodar o LiteLLM; conferimos que o agente monta e que o schema das ferramentas sai certo."""
    import mini_openai_agents

    agente = mini_openai_agents.criar_agente()
    nomes = sorted(t.name for t in agente.tools)
    assert nomes == ["calculadora", "serie_bcb"], nomes
    esquema = next(t for t in agente.tools if t.name == "serie_bcb").params_json_schema
    assert set(esquema["required"]) == {"codigo", "data_inicial", "data_final"}, esquema
    print("ok: openai-agents (monta e gera o schema; a chamada real precisa de chave)")


if __name__ == "__main__":
    teste_langgraph()
    teste_pydantic_ai()
    teste_openai_agents_so_monta()
    print("todos os testes passaram")
