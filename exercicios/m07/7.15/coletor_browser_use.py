"""7.15: o mesmo coletor, agora com um navegador de verdade (Browser Use 1.0) para páginas com JavaScript.

Browser Use 1.0 (MIT, mantido pela empresa Browser Use): o modelo escreve código Python que controla o Chrome pelo
protocolo CDP. Por padrão, `Browser()` usa um navegador NA NUVEM deles (precisa de BROWSER_USE_API_KEY e é cobrado à parte).
Aqui usamos `Browser('chromium')`: um Chrome/Edge/Chromium local, que não custa nada além dos tokens do modelo.

pip install "browser-use==1.0.12"    (Python 3.11 ou mais novo; precisa de Chrome ou Edge instalado)
Precisa de ANTHROPIC_API_KEY. Custo típico: US$ 0,01 a 0,05 por tarefa com o Haiku 5.5 (vários passos com capturas de tela).
"""
import sys

from browser_use import Agent, Browser
from browser_use.llm import ChatAnthropic

TAREFA = (
    "Abra {url}. Quando a tabela de reuniões do Copom aparecer, leia a linha mais recente "
    "e devolva um JSON com as chaves reuniao, data e meta_selic. Não invente valores."
)


def montar_agente(url: str, llm=None, browser=None) -> Agent:
    llm = llm or ChatAnthropic("claude-haiku-5-5")
    browser = browser or Browser(
        "chromium",
        headless=False,  # você vê o navegador trabalhando; troque para True para rodar escondido
        allowed_domains=["127.0.0.1", "www.bcb.gov.br"],  # o agente só navega nesses domínios
    )
    # judge=False: sem ele o Browser Use faz uma chamada extra ao modelo no fim para "julgar" a execução (custo a mais).
    return Agent(TAREFA.format(url=url), llm=llm, browser=browser, judge=False)


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8770/dinamica"
    resultado = montar_agente(url).run_sync(max_steps=15)  # teto de 15 chamadas ao modelo
    print(resultado.final_result())
    print("tokens:", resultado.usage)
    print("custo estimado (US$):", resultado.cost_usd)
