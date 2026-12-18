"""7.10: testa as ferramentas do servidor sem acessar a internet (resposta de exemplo salva)."""
import asyncio

from mcp import Client

import servidor_bcb

EXEMPLO = [{"data": "29/01/2025", "valor": "12.25"}, {"data": "30/01/2025", "valor": "13.25"}]
servidor_bcb.baixar_json = lambda url: EXEMPLO


async def principal():
    async with Client(servidor_bcb.mcp) as cliente:  # servidor na mesma memória, sem subprocesso
        r = await cliente.call_tool("buscar_serie", {"codigo": 432, "data_inicial": "29/01/2025", "data_final": "30/01/2025"})
        print(r.content[0].text)
        assert "30/01/2025: 13.25" in r.content[0].text
        r = await cliente.call_tool("buscar_serie", {"codigo": 432, "data_inicial": "2025-01-29", "data_final": "30/01/2025"})
        assert r.content[0].text.startswith("Erro:")
        r = await cliente.call_tool("ultimos_valores", {"codigo": 433, "quantidade": 2})
        print(r.content[0].text)
    print("ok")


asyncio.run(principal())
