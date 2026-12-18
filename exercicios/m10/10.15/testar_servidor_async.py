"""Chama o servidor_async.py na memória, como o teste_sem_rede.py do 7.10."""
import asyncio

from mcp import Client

import servidor_async


async def principal():
    async with Client(servidor_async.mcp) as cliente:
        a, b = await asyncio.gather(
            cliente.call_tool("cotacao_simulada", {"ticker": "PETR4"}),
            cliente.call_tool("dobro", {"x": 21}),
        )
        print(a.content[0].text)
        print(b.content[0].text)


asyncio.run(principal())
