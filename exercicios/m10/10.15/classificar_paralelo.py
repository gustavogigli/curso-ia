"""Capítulo 10.15: classificar manchetes em paralelo com a API (Haiku 5.5).

Modo grátis, sem chave:   python classificar_paralelo.py --simulado
Modo real (usa API paga): python classificar_paralelo.py
Custo estimado do modo real: 12 manchetes ≈ US$ 0,00015 (veja a conta no capítulo).
"""
import asyncio
import sys
import time
from types import SimpleNamespace

MODELO = "claude-haiku-5-5"
PRECO_ENTRADA = 0.10     # US$ por milhão de tokens (prompts até 100 mil tokens)
PRECO_SAIDA = 0.50
SIMULTANEAS = 4          # teto de chamadas ao mesmo tempo (respeita limites de taxa, capítulo 6.12)

SISTEMA = (
    "Classifique a manchete econômica como ALTA, BAIXA ou NEUTRA para o mercado de ações brasileiro. "
    "Responda com uma única palavra."
)

MANCHETES = [
    "Copom mantém a Selic e sinaliza cortes no próximo ano",
    "Dólar sobe com ruído fiscal e Ibovespa recua",
    "IPCA vem abaixo do esperado pelo mercado",
    "Petrobras anuncia aumento de dividendos extraordinários",
    "Varejo fecha o trimestre com queda nas vendas",
    "PIB cresce acima da projeção no segundo trimestre",
    "Agência rebaixa a nota de crédito do país",
    "Vale mantém produção estável no trimestre",
    "Bancos reportam lucro recorde e inadimplência estável",
    "Governo anuncia novo pacote de gastos fora da meta",
    "Exportações de soja batem recorde histórico",
    "Taxa de desemprego sobe pelo terceiro mês seguido",
]


class ClienteSimulado:
    """Imita client.messages.create sem rede: devolve uma resposta no formato da API."""

    def __init__(self):
        self.messages = self

    async def create(self, **kwargs):
        await asyncio.sleep(0.3)            # latência fingida
        texto = kwargs["messages"][0]["content"].lower()
        rotulo = "BAIXA" if any(p in texto for p in ("recua", "queda", "rebaixa", "sobe pelo", "fora da meta")) else "ALTA"
        return SimpleNamespace(
            content=[SimpleNamespace(type="text", text=rotulo)],
            usage=SimpleNamespace(input_tokens=90, output_tokens=4),
            stop_reason="end_turn",
        )


async def classificar(cliente, manchete: str, limite: asyncio.Semaphore):
    async with limite:
        resposta = await cliente.messages.create(
            model=MODELO,
            max_tokens=64,
            thinking={"type": "disabled"},      # sem raciocínio: resposta de uma palavra
            system=SISTEMA,
            messages=[{"role": "user", "content": manchete}],
        )
    texto = "".join(b.text for b in resposta.content if b.type == "text").strip()
    custo = (resposta.usage.input_tokens * PRECO_ENTRADA + resposta.usage.output_tokens * PRECO_SAIDA) / 1_000_000
    return manchete, texto, custo


async def principal(simulado: bool) -> None:
    if simulado:
        cliente = ClienteSimulado()
    else:
        import anthropic

        cliente = anthropic.AsyncAnthropic()    # lê ANTHROPIC_API_KEY, como no 6.4

    limite = asyncio.Semaphore(SIMULTANEAS)
    inicio = time.perf_counter()
    resultados = await asyncio.gather(*(classificar(cliente, m, limite) for m in MANCHETES))
    duracao = time.perf_counter() - inicio

    for manchete, rotulo, _ in resultados:
        print(f"{rotulo:6} {manchete}")
    total = sum(c for _, _, c in resultados)
    print(f"{len(resultados)} chamadas em {duracao:.1f}s, custo US$ {total:.6f}")


if __name__ == "__main__":
    asyncio.run(principal(simulado="--simulado" in sys.argv))
