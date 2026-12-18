"""7.10: cliente de teste. Abre o servidor por stdio e chama as ferramentas, como um host faria."""
import asyncio
import sys
from pathlib import Path

from mcp import Client
from mcp.client.stdio import StdioServerParameters

CAMINHO = str(Path(__file__).resolve().parent / "servidor_bcb.py")


async def principal():
    parametros = StdioServerParameters(command=sys.executable, args=[CAMINHO])
    async with Client(parametros) as cliente:
        ferramentas = await cliente.list_tools()
        for f in ferramentas.tools:
            print("ferramenta:", f.name)
        resultado = await cliente.call_tool("listar_series_comuns", {})
        print(resultado.content[0].text)


asyncio.run(principal())
