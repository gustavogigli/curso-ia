"""7.13: monta o crew do mini_crewai.py sem chave (rode no venv com Python 3.13)."""
import os

os.environ.setdefault("ANTHROPIC_API_KEY", "sk-ant-falso")  # só para construir o objeto; nada é enviado
os.environ.setdefault("CREWAI_DISABLE_TELEMETRY", "true")
import ferramentas_comuns as comuns  # noqa: E402
import mini_crewai  # noqa: E402

comuns.simular_banco_central()
crew = mini_crewai.montar_crew(comuns.PERGUNTA)
agente = crew.agents[0]
print("modelo:", type(agente.llm).__name__, getattr(agente.llm, "model", "?"))
print("ferramentas:", sorted(t.name for t in agente.tools))
# Executa a ferramenta direto (o CrewAI chama .run com os argumentos que o modelo escolher).
print(agente.tools[1].run(codigo=432, data_inicial="31/01/2025", data_final="31/01/2025"))
print("ok: crewai monta e a ferramenta roda (a chamada ao modelo precisa de chave)")
