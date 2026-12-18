"""7.10: testa o agente com o servidor MCP SEM rede e SEM API: servidor na memória e modelo falso."""
import asyncio
from types import SimpleNamespace as NS

import agente_mcp
import servidor_bcb

agente = agente_mcp.agente
servidor_bcb.baixar_json = lambda url: [{"data": "30/01/2025", "valor": "13.25"}]


class MensagensFalsas:
    def __init__(self):
        self.passo = 0

    def create(self, **argumentos):
        self.passo += 1
        nomes = {t["name"] for t in argumentos["tools"]}
        assert {"buscar_serie", "ultimos_valores", "listar_series_comuns", "calculadora"} <= nomes, nomes
        uso = NS(input_tokens=500, output_tokens=60)
        if self.passo == 1:
            pedido = NS(type="tool_use", id="t1", name="buscar_serie",
                        input={"codigo": 432, "data_inicial": "30/01/2025", "data_final": "30/01/2025"})
            return NS(content=[pedido], stop_reason="tool_use", usage=uso)
        ultimo = argumentos["messages"][-1]["content"][0]
        assert "13.25" in ultimo["content"], ultimo
        return NS(content=[NS(type="text", text="A meta era 13,25%.")], stop_reason="end_turn", usage=uso)


agente.criar_cliente = lambda: NS(messages=MensagensFalsas())
resposta = asyncio.run(agente_mcp.responder(servidor_bcb.mcp, "Qual a meta da Selic em 30/01/2025?"))
assert resposta == "A meta era 13,25%.", resposta
print("agente com servidor MCP na memória: ok")
