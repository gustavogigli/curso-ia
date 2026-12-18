"""7.13: o mesmo mini-agente em Pydantic AI 2.x (funções Python viram ferramentas; o loop é escondido).

pip install "pydantic-ai-slim[anthropic]"   (precisa de ANTHROPIC_API_KEY para rodar de verdade)
Custo de uma execução com o Haiku 5.5: cerca de US$ 0,001.
"""
from pydantic_ai import Agent

import ferramentas_comuns as comuns


def criar_agente(modelo="anthropic:claude-haiku-5-5") -> Agent:
    return Agent(
        modelo,
        instructions=comuns.SISTEMA,
        tools=[comuns.calculadora, comuns.serie_bcb],  # o docstring e os tipos viram o schema
    )


def rodar(pergunta: str, modelo="anthropic:claude-haiku-5-5") -> str:
    agente = criar_agente(modelo)
    resultado = agente.run_sync(pergunta)
    uso = resultado.usage  # propriedade (nas versões 1.x era um método)
    custo = (uso.input_tokens * 0.10 + uso.output_tokens * 0.50) / 1_000_000
    print(f"[pydantic-ai] requisições={uso.requests} entrada={uso.input_tokens} saída={uso.output_tokens} custo estimado=US$ {custo:.6f}")
    return resultado.output


if __name__ == "__main__":
    print(rodar(comuns.PERGUNTA))
