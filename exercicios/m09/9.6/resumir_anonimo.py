"""9.6: anonimiza um texto, envia ao Haiku 5.5 para resumir e restaura os dados na resposta.

Uso: python resumir_anonimo.py --offline   (só mostra o que SERIA enviado; sem API)
     python resumir_anonimo.py             (chama a API; custo estimado: US$ 0,0003)
"""
import sys

from anonimizar import anonimizar, restaurar

TEXTO = (
    "Prezados, sou Maria S., CPF 529.982.247-25. Meu e-mail é maria@exemplo.com.br e o telefone (11) 91234-5678. "
    "Gostaria de renegociar o contrato da empresa 11.222.333/0001-81, cuja parcela de R$ 4.800,00 venceu em 05/12. "
    "Peço revisão dos juros, pois a Selic caiu desde a assinatura."
)

anonimo, mapa = anonimizar(TEXTO)
print("Texto que será enviado:")
print(anonimo)

if "--offline" in sys.argv:
    raise SystemExit(0)

import anthropic

client = anthropic.Anthropic()
r = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1024,
    output_config={"effort": "low"},
    system="Resuma o pedido do cliente em 2 frases e diga qual é a ação pedida. Mantenha os marcadores como <CPF_1> sem alterá-los.",
    messages=[{"role": "user", "content": anonimo}],
)
resposta = "".join(b.text for b in r.content if b.type == "text")
print("\nResposta do modelo (com marcadores):")
print(resposta)
print("\nResposta com os dados restaurados, só na sua máquina:")
print(restaurar(resposta, mapa))
custo = (r.usage.input_tokens * 0.10 + r.usage.output_tokens * 0.50) / 1_000_000
print(f"\ncusto US$ {custo:.6f}")
