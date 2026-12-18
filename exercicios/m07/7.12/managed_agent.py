"""7.12: o mesmo tipo de tarefa num agente hospedado pela Anthropic (Managed Agents, beta).

ATENÇÃO: cada sessão é cobrada em tokens + US$ 0,08 por hora de sessão em execução.
Rode só depois de ler o capítulo 7.12. Precisa de ANTHROPIC_API_KEY.
O SDK `anthropic` já envia o cabeçalho beta (managed-agents-2026-04-01) sozinho.
"""
import sys

import anthropic

MODELO = "claude-haiku-5-5"
PRECO_ENTRADA, PRECO_SAIDA, PRECO_HORA = 0.10, 0.50, 0.08  # US$ por MTok e por hora de sessão


def criar_agente(client):
    return client.beta.agents.create(
        name="Analista de juros",
        model=MODELO,
        system="Você é um analista econômico. Responda em português do Brasil, de forma curta.",
        tools=[
            {
                "type": "agent_toolset_20260401",
                "configs": [  # desliga a busca na web: o exemplo só precisa do sandbox (bash e arquivos)
                    {"name": "web_search", "enabled": False},
                    {"name": "web_fetch", "enabled": False},
                ],
            }
        ],
    )


def criar_ambiente(client):
    return client.beta.environments.create(
        name="curso-ia-env",
        config={"type": "cloud", "networking": {"type": "limited", "allow_package_managers": True}},
    )


def rodar_sessao(client, agente, ambiente, tarefa: str) -> str:
    sessao = client.beta.sessions.create(agent=agente.id, environment_id=ambiente.id, title="curso-ia 7.12")
    texto = []
    with client.beta.sessions.events.stream(sessao.id) as fluxo:
        client.beta.sessions.events.send(
            sessao.id,
            events=[{"type": "user.message", "content": [{"type": "text", "text": tarefa}]}],
        )
        for evento in fluxo:
            if evento.type == "agent.message":
                texto += [b.text for b in evento.content if b.type == "text"]
            elif evento.type == "agent.tool_use":
                print(f"  [ferramenta: {evento.name}]")
            elif evento.type == "session.status_idle":
                break
    return "".join(texto)


def custo_estimado(tokens_entrada: int, tokens_saida: int, minutos_em_execucao: float) -> float:
    """tokens × preço do modelo + horas de sessão em execução × US$ 0,08 (a hora só conta enquanto a sessão está `running`)."""
    tokens = (tokens_entrada * PRECO_ENTRADA + tokens_saida * PRECO_SAIDA) / 1_000_000
    return tokens + (minutos_em_execucao / 60) * PRECO_HORA


if __name__ == "__main__":
    tarefa = " ".join(sys.argv[1:]) or (
        "Crie um script Python que calcula o juro real ex-ante: (1+selic)/(1+ipca_esperado)-1, "
        "com selic=15% e ipca_esperado=4,5% ao ano. Rode o script e me diga o resultado."
    )
    client = anthropic.Anthropic()
    agente = criar_agente(client)
    ambiente = criar_ambiente(client)
    print("agente:", agente.id, "| ambiente:", ambiente.id)
    print(rodar_sessao(client, agente, ambiente, tarefa))
    print("Confira o custo real no Console (aba Usage). Estimativa para 3 min e 20 mil tokens de entrada, 3 mil de saída:")
    print(f"US$ {custo_estimado(20_000, 3_000, 3):.4f}")
