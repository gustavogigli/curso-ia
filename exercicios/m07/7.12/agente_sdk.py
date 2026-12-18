"""7.12: o agente do 7.3 reescrito com o Claude Agent SDK.

As três ferramentas (calculadora, serie_bcb, ler_arquivo) são as MESMAS do 7.3:
aqui só trocamos o motor. O loop (pensar, agir, observar) agora vive dentro do SDK.

Uso (precisa de ANTHROPIC_API_KEY):
    python agente_sdk.py "Qual era a meta da Selic em 31/01/2025?"
"""
import asyncio
import sys
from pathlib import Path

# Reaproveita o agente do 7.3 (pasta irmã). Só importamos as ferramentas.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.3"))
import agente as base  # noqa: E402

from claude_agent_sdk import (  # noqa: E402
    AssistantMessage,
    ClaudeAgentOptions,
    ResultMessage,
    TextBlock,
    ToolUseBlock,
    create_sdk_mcp_server,
    query,
    tool,
)

MODELO = "claude-haiku-5-5"
NOME_SERVIDOR = "fin"  # as ferramentas ficam com o nome mcp__fin__<ferramenta>


def criar_ferramenta(definicao: dict):
    """Transforma uma definição do 7.3 numa ferramenta do SDK (função async)."""
    nome = definicao["name"]

    @tool(nome, definicao["description"], definicao["input_schema"])
    async def ferramenta(args):
        # executar_ferramenta é síncrona (usa urllib); to_thread evita travar o loop async.
        texto = await asyncio.to_thread(base.executar_ferramenta, nome, args)
        return {
            "content": [{"type": "text", "text": texto}],
            "is_error": texto.startswith("Erro:"),
        }

    return ferramenta


def montar_opcoes(max_turnos: int = 10, teto_usd: float = 0.50, env: dict | None = None) -> ClaudeAgentOptions:
    ferramentas = [criar_ferramenta(d) for d in base.FERRAMENTAS]
    servidor = create_sdk_mcp_server(name=NOME_SERVIDOR, version="1.0.0", tools=ferramentas)
    return ClaudeAgentOptions(
        model=MODELO,
        system_prompt=base.SISTEMA,
        mcp_servers={NOME_SERVIDOR: servidor},
        allowed_tools=[f"mcp__{NOME_SERVIDOR}__{d['name']}" for d in base.FERRAMENTAS],
        tools=[],  # remove Bash, Read, Write etc.: o agente só tem as 3 ferramentas
        setting_sources=[],  # não carrega CLAUDE.md, skills nem configurações da sua máquina
        max_turns=max_turnos,
        max_budget_usd=teto_usd,
        env=env or {},  # variáveis extras para o processo do SDK (os testes usam para apontar para a API falsa)
    )


async def consumir(fluxo) -> dict:
    """Lê as mensagens do SDK e devolve um resumo. Não depende da rede: dá para testar com mensagens falsas."""
    resumo = {"texto": "", "chamadas": [], "custo": None, "turnos": None, "erro": False, "tokens": {}}
    async for mensagem in fluxo:
        if isinstance(mensagem, AssistantMessage):
            for bloco in mensagem.content:
                if isinstance(bloco, ToolUseBlock):
                    resumo["chamadas"].append((bloco.name, bloco.input))
                elif isinstance(bloco, TextBlock):
                    resumo["texto"] = bloco.text  # o último texto é a resposta
        elif isinstance(mensagem, ResultMessage):
            resumo["custo"] = mensagem.total_cost_usd
            resumo["turnos"] = mensagem.num_turns
            resumo["erro"] = mensagem.is_error
            resumo["tokens"] = mensagem.usage or {}
            if mensagem.result:
                resumo["texto"] = mensagem.result
    return resumo


async def rodar_agente_sdk(pergunta: str, **kwargs) -> dict:
    return await consumir(query(prompt=pergunta, options=montar_opcoes(**kwargs)))


def imprimir(resumo: dict) -> None:
    for nome, entrada in resumo["chamadas"]:
        print(f"  ferramenta {nome}({entrada})")
    print(resumo["texto"])
    uso = resumo["tokens"]
    print(
        f"\nturnos={resumo['turnos']} entrada={uso.get('input_tokens')} "
        f"saída={uso.get('output_tokens')} cache_leitura={uso.get('cache_read_input_tokens')}"
    )
    custo = resumo["custo"]
    print(f"custo estimado pelo SDK: US$ {custo:.6f}" if custo is not None else "custo: indisponível")


if __name__ == "__main__":
    pergunta = " ".join(sys.argv[1:]) or "Qual era a meta da Selic em 31/01/2025 e em 31/01/2024?"
    imprimir(asyncio.run(rodar_agente_sdk(pergunta)))
