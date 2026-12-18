"""7.12: testes do agente_sdk.py sem chave e sem custo, contra a API falsa local."""
import asyncio
import threading

import agente_sdk
import servidor_falso
from claude_agent_sdk import AssistantMessage, ResultMessage, TextBlock, ToolUseBlock, query


def teste_ferramenta_direto():
    """A ferramenta do SDK chama a mesma função do 7.3."""
    calc = agente_sdk.criar_ferramenta(agente_sdk.base.FERRAMENTAS[0])
    saida = asyncio.run(calc.handler({"expressao": "(13.25 + 12.25) / 2"}))
    assert saida["content"][0]["text"] == "12.75", saida
    assert saida["is_error"] is False
    erro = asyncio.run(calc.handler({"expressao": "1/0"}))
    assert erro["is_error"] is True and erro["content"][0]["text"].startswith("Erro:"), erro
    print("ok: ferramenta direto")


def teste_consumir_mensagens_falsas():
    """Lê mensagens montadas à mão no formato documentado do SDK."""

    async def fluxo():
        yield AssistantMessage(content=[ToolUseBlock(id="t1", name="mcp__fin__calculadora", input={"expressao": "1+1"})], model="claude-haiku-5-5")
        yield AssistantMessage(content=[TextBlock(text="Deu 2.")], model="claude-haiku-5-5")
        yield ResultMessage(subtype="success", duration_ms=1, duration_api_ms=1, is_error=False, num_turns=2,
                            session_id="s", total_cost_usd=0.0003, usage={"input_tokens": 1500, "output_tokens": 60}, result="Deu 2.")

    resumo = asyncio.run(agente_sdk.consumir(fluxo()))
    assert resumo["texto"] == "Deu 2." and resumo["custo"] == 0.0003 and resumo["turnos"] == 2
    assert resumo["chamadas"] == [("mcp__fin__calculadora", {"expressao": "1+1"})]
    print("ok: consumir mensagens falsas")


def teste_fluxo_completo_com_api_falsa():
    """Roda o SDK de verdade (processo do Claude Code incluído), mas contra o servidor falso."""
    servidor = servidor_falso.iniciar(8765)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    env = {
        "ANTHROPIC_BASE_URL": "http://127.0.0.1:8765",
        "ANTHROPIC_API_KEY": "sk-ant-falso",
        "NO_PROXY": "127.0.0.1,localhost",
    }
    try:
        opcoes = agente_sdk.montar_opcoes(max_turnos=5, env=env)
        resumo = asyncio.run(agente_sdk.consumir(query(prompt="Média de 13,25 e 12,25?", options=opcoes)))
    finally:
        servidor.shutdown()
    assert resumo["chamadas"][0][0] == "mcp__fin__calculadora", resumo
    assert "12.75" in resumo["texto"], resumo
    assert resumo["turnos"] == 2 and resumo["erro"] is False, resumo
    modelos = {r["corpo"].get("model") for r in servidor_falso.REGISTRO}
    assert "claude-haiku-5-5" in modelos, modelos
    print("ok: fluxo completo com API falsa; custo estimado pelo SDK:", resumo["custo"])


if __name__ == "__main__":
    teste_ferramenta_direto()
    teste_consumir_mensagens_falsas()
    teste_fluxo_completo_com_api_falsa()
    print("todos os testes passaram")
