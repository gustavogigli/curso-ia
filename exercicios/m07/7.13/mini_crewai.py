"""7.13: o mini-agente no CrewAI 1.15 (Agent + Task + Crew). Exige Python MENOR que 3.14: use o venv com 3.13.

py -3.13 -m venv .venv313 ; .\\.venv313\\Scripts\\Activate.ps1 ; pip install "crewai[anthropic]==1.15.52"
Precisa de ANTHROPIC_API_KEY para rodar de verdade.
"""
from crewai import LLM, Agent, Crew, Task
from crewai.tools import tool

import ferramentas_comuns as comuns


@tool("calculadora")
def calculadora(expressao: str) -> str:
    """Calcula uma expressão aritmética, por exemplo '(13.25 + 12.25) / 2'."""
    return comuns.calculadora(expressao)


@tool("serie_bcb")
def serie_bcb(codigo: int, data_inicial: str, data_final: str) -> str:
    """Busca uma série do SGS do Banco Central (432 = meta Selic). Datas em dd/mm/aaaa."""
    return comuns.serie_bcb(codigo, data_inicial, data_final)


def montar_crew(pergunta: str) -> Crew:
    llm = LLM(model="anthropic/claude-haiku-5-5", max_tokens=2048)
    analista = Agent(
        role="Analista de juros",
        goal="Responder perguntas sobre a taxa Selic com números exatos",
        backstory=comuns.SISTEMA,
        tools=[calculadora, serie_bcb],
        llm=llm,
        max_iter=8,
    )
    tarefa = Task(description=pergunta, expected_output="Resposta curta em português, com a fonte dos números", agent=analista)
    return Crew(agents=[analista], tasks=[tarefa])


if __name__ == "__main__":
    saida = montar_crew(comuns.PERGUNTA).kickoff()
    print(saida.raw)
    print(saida.token_usage)  # prompt_tokens, completion_tokens, total_tokens
