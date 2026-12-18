"""Capítulo 10.15: um servidor MCP mínimo com ferramenta `async def` (padrão do 7.10)."""
import asyncio

from mcp.server.mcpserver import MCPServer

mcp = MCPServer("demo-async")


@mcp.tool()
async def cotacao_simulada(ticker: str) -> str:
    """Devolve uma cotação fictícia depois de uma 'consulta' de 0,2 s."""
    await asyncio.sleep(0.2)
    return f"{ticker}: R$ 38,42 (simulado)"


@mcp.tool()
def dobro(x: int) -> int:
    """Ferramenta comum (def): o SDK aceita as duas formas."""
    return x * 2


if __name__ == "__main__":
    mcp.run(transport="stdio")
