"""7.9: inspeciona um servidor MCP (stdio) ANTES de você conectá-lo a um agente.

Uso:  python inspetor_mcp.py COMANDO [ARGUMENTOS...]
Ex.:  python inspetor_mcp.py python ..\\7.10\\servidor_bcb.py
      python inspetor_mcp.py npx -y @modelcontextprotocol/server-filesystem C:\\Users\\gusta\\cursos\\teste-mcp

Mostra nome, descrição e parâmetros de cada ferramenta, recurso e prompt. Não custa nada: não usa a API da Anthropic.
Lembre: a descrição de uma ferramenta vai para o contexto do modelo. Leia tudo antes de confiar.
"""
import asyncio
import sys

from mcp import Client
from mcp.client.stdio import StdioServerParameters


async def inspecionar(comando, argumentos):
    parametros = StdioServerParameters(command=comando, args=argumentos)
    async with Client(parametros) as cliente:
        info = cliente.server_info
        print(f"Servidor: {info.name if info else '?'} {info.version if info else ''}")
        if cliente.instructions:
            print("Instruções do servidor:", cliente.instructions)

        ferramentas = (await cliente.list_tools()).tools
        print(f"\n{len(ferramentas)} ferramenta(s):")
        for f in ferramentas:
            parametros_f = list((f.input_schema or {}).get("properties", {}))
            print(f"  - {f.name}({', '.join(parametros_f)})")
            print(f"      {(f.description or '(sem descrição)').strip().splitlines()[0]}")

        if cliente.server_capabilities.resources:
            recursos = (await cliente.list_resources()).resources
            print(f"\n{len(recursos)} recurso(s):")
            for r in recursos:
                print(f"  - {r.uri}  {r.name}")

        if cliente.server_capabilities.prompts:
            prompts = (await cliente.list_prompts()).prompts
            print(f"\n{len(prompts)} prompt(s):")
            for p in prompts:
                print(f"  - {p.name}: {p.description}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Uso: python inspetor_mcp.py COMANDO [ARGUMENTOS...]")
    asyncio.run(inspecionar(sys.argv[1], sys.argv[2:]))
