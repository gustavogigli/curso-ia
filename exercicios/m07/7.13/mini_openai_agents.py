"""7.13: o mini-agente no OpenAI Agents SDK, com um modelo Claude pelo adaptador LiteLLM (beta).

pip install "openai-agents[litellm]"   (precisa de ANTHROPIC_API_KEY)
O SDK é da OpenAI, mas aceita outros provedores por adaptadores. A documentação chama o adaptador
LiteLLM de "beta, melhor esforço": valide o caminho antes de depender dele.
"""
from agents import Agent, ModelSettings, Runner, function_tool
from agents.extensions.models.litellm_model import LitellmModel

import ferramentas_comuns as comuns


def criar_agente() -> Agent:
    return Agent(
        name="Analista de juros",
        instructions=comuns.SISTEMA,
        model=LitellmModel(model="anthropic/claude-haiku-5-5"),  # lê ANTHROPIC_API_KEY do ambiente
        model_settings=ModelSettings(include_usage=True),
        tools=[function_tool(comuns.calculadora), function_tool(comuns.serie_bcb)],
    )


if __name__ == "__main__":
    resultado = Runner.run_sync(criar_agente(), comuns.PERGUNTA, max_turns=8)
    print(resultado.final_output)
    uso = resultado.context_wrapper.usage
    print(f"entrada={uso.input_tokens} saída={uso.output_tokens} custo estimado=US$ {(uso.input_tokens * 0.10 + uso.output_tokens * 0.50) / 1_000_000:.6f}")
