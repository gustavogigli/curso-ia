"""6.12: provoca erros de propósito para você ver as mensagens. Não precisa de chave válida
para o primeiro teste e quase não gasta nada nos outros."""
import anthropic

# Teste 1: chave inválida -> 401 (não gasta nada; a chamada é recusada antes).
cliente_ruim = anthropic.Anthropic(api_key="sk-ant-chave-que-nao-existe")
try:
    cliente_ruim.messages.create(
        model="claude-haiku-5-5", max_tokens=16,
        messages=[{"role": "user", "content": "oi"}],
    )
except anthropic.AuthenticationError as erro:
    print("Teste 1:", erro.status_code, erro.type, "| id:", erro.request_id)

# Os testes 2 e 3 usam a chave real da variável de ambiente.
client = anthropic.Anthropic()

# Teste 2: modelo inexistente -> 404 (não gasta nada).
try:
    client.messages.create(
        model="claude-haiku-9-9", max_tokens=16,
        messages=[{"role": "user", "content": "oi"}],
    )
except anthropic.NotFoundError as erro:
    print("Teste 2:", erro.status_code, erro.type, "|", erro.api_message)

# Teste 3: max_tokens=1 -> resposta cortada, stop_reason "max_tokens" (gasta frações de centavo).
resposta = client.messages.create(
    model="claude-haiku-5-5", max_tokens=1,
    messages=[{"role": "user", "content": "Explique o que é a Selic."}],
)
print("Teste 3:", resposta.stop_reason, "| tokens de saída:", resposta.usage.output_tokens)
