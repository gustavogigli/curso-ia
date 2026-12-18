"""7.10: o agente do 7.3 usando as ferramentas do seu servidor MCP (servidor_bcb.py).

Uso:  python agente_mcp.py "Qual era a meta da Selic em 30/01/2025?"

O agente abre o servidor por stdio, lista as ferramentas dele, entrega ao modelo (junto com a calculadora local do 7.3)
e encaminha cada tool_use do modelo para o servidor. Custo estimado (Haiku 5.5): ~3 chamadas de ~1.000 tokens de
entrada e ~150 de saída: (3.000 x 0,10 + 450 x 0,50) / 1.000.000 = US$ 0,0005.
"""
import asyncio
import sys
from pathlib import Path

from mcp import Client
from mcp.client.stdio import StdioServerParameters

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.3"))
import agente  # noqa: E402

SERVIDOR = str(Path(__file__).resolve().parent / "servidor_bcb.py")
PERGUNTA_PADRAO = "Qual era a meta da Selic em 29/01/2025 e em 30/01/2025? Quanto subiu, em pontos percentuais?"


def ferramentas_do_servidor(lista):
    """Converte as ferramentas MCP para o formato da API da Anthropic (name, description, input_schema)."""
    return [{"name": t.name, "description": t.description or "", "input_schema": t.input_schema} for t in lista]


async def responder(alvo, pergunta, modelo="claude-haiku-5-5", max_passos=10):
    """`alvo` é o que o Client aceita: parâmetros de um subprocesso stdio ou um servidor na memória (testes)."""
    async with Client(alvo) as cliente:
        ferramentas_mcp = ferramentas_do_servidor((await cliente.list_tools()).tools)
        nomes_mcp = {f["name"] for f in ferramentas_mcp}
        laco = asyncio.get_running_loop()

        def executor(nome, entrada):  # roda na thread do agente (código síncrono do 7.3)
            if nome not in nomes_mcp:
                return agente.executar_ferramenta(nome, entrada)  # calculadora local
            futuro = asyncio.run_coroutine_threadsafe(cliente.call_tool(nome, entrada), laco)
            try:
                resultado = futuro.result(timeout=60)
            except Exception as erro:
                return f"Erro: a chamada ao servidor MCP falhou ({erro})."
            texto = "".join(b.text for b in resultado.content if b.type == "text")
            return f"Erro: {texto}" if resultado.is_error and not texto.startswith("Erro:") else texto

        return await asyncio.to_thread(
            agente.rodar_agente,
            pergunta,
            modelo,
            max_passos,
            ferramentas=ferramentas_mcp + [agente.FERRAMENTAS[0]],
            executor=executor,
        )


if __name__ == "__main__":
    pergunta = " ".join(sys.argv[1:]) or PERGUNTA_PADRAO
    parametros = StdioServerParameters(command=sys.executable, args=[SERVIDOR])
    print(asyncio.run(responder(parametros, pergunta)))
