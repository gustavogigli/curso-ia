"""9.3: testa registro.py sem API, com um cliente falso. Rode: python teste_registro.py"""
import json
import os
from types import SimpleNamespace as NS

from registro import chamar_com_log


class MensagensFalsas:
    def create(self, **kwargs):
        uso = NS(input_tokens=2000, output_tokens=300, cache_creation_input_tokens=0, cache_read_input_tokens=0)
        return NS(usage=uso, stop_reason="end_turn", content=[NS(type="text", text="ok")])


cliente = NS(messages=MensagensFalsas())
arquivo = "log_teste.jsonl"
if os.path.exists(arquivo):
    os.remove(arquivo)
chamar_com_log(cliente, tarefa="teste", arquivo=arquivo, model="claude-haiku-5-5", max_tokens=100,
               messages=[{"role": "user", "content": "oi"}])
with open(arquivo, encoding="utf-8") as f:
    registro = json.loads(f.readline())
print(registro)
assert registro["tokens_in"] == 2000 and registro["tokens_out"] == 300
assert abs(registro["custo_usd"] - 0.00035) < 1e-9  # (2000*0,10 + 300*0,50)/1.000.000
os.remove(arquivo)
print("tudo certo")
