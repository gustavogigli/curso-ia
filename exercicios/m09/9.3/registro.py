"""9.3: envolve client.messages.create e grava uma linha JSON por chamada (JSON Lines) em log_chamadas.jsonl.

Uso no seu código:
    from registro import chamar_com_log
    resposta = chamar_com_log(client, tarefa="resumo_ata", model="claude-haiku-5-5",
                              max_tokens=2048, messages=[...])
Não grava o texto do prompt nem da resposta, só metadados (privacidade: capítulo 9.6).
"""
import json
import time
import uuid
from datetime import datetime, timezone

ARQUIVO_LOG = "log_chamadas.jsonl"

# US$ por milhão de tokens (18/12/2026): entrada, saída
PRECOS = {
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-opus-5-5": (4.00, 20.00),
}
MULT_ESCRITA_CACHE = 1.25
# leitura do cache: 0,10 da entrada no Haiku 5.5; 0,05 no Sonnet 5.5 e no Opus 5.5 (página de preços, 18/12/2026)
MULT_LEITURA_CACHE = {"claude-haiku-5-5": 0.10, "claude-sonnet-5-5": 0.05, "claude-opus-5-5": 0.05}


def custo_usd(modelo, uso):
    """Custo de uma chamada a partir do objeto usage (prompts até 100 mil tokens)."""
    p_ent, p_sai = PRECOS[modelo]
    escrita = getattr(uso, "cache_creation_input_tokens", 0) or 0
    leitura = getattr(uso, "cache_read_input_tokens", 0) or 0
    total = (
        uso.input_tokens * p_ent
        + escrita * p_ent * MULT_ESCRITA_CACHE
        + leitura * p_ent * MULT_LEITURA_CACHE[modelo]
        + uso.output_tokens * p_sai
    )
    return total / 1_000_000


def gravar(registro, arquivo=ARQUIVO_LOG):
    with open(arquivo, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(registro, ensure_ascii=False) + "\n")


def chamar_com_log(client, tarefa, arquivo=ARQUIVO_LOG, **kwargs):
    registro = {
        "id": uuid.uuid4().hex[:12],
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "tarefa": tarefa,
        "modelo": kwargs.get("model"),
    }
    inicio = time.perf_counter()
    try:
        resposta = client.messages.create(**kwargs)
    except Exception as erro:  # registra a falha e deixa o erro continuar subindo
        registro.update(ok=False, erro=type(erro).__name__,
                        latencia_ms=round((time.perf_counter() - inicio) * 1000))
        gravar(registro, arquivo)
        raise
    uso = resposta.usage
    registro.update(
        ok=True,
        latencia_ms=round((time.perf_counter() - inicio) * 1000),
        tokens_in=uso.input_tokens,
        tokens_out=uso.output_tokens,
        cache_escrita=getattr(uso, "cache_creation_input_tokens", 0) or 0,
        cache_leitura=getattr(uso, "cache_read_input_tokens", 0) or 0,
        parada=resposta.stop_reason,
        custo_usd=round(custo_usd(kwargs["model"], uso), 8),
    )
    gravar(registro, arquivo)
    return resposta
