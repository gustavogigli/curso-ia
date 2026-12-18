"""13.4: usa a biblioteca `openai` apontando para um servidor LOCAL compativel (Ollama ou LM Studio).
Ollama:    URL http://localhost:11434/v1   (modelo, por exemplo, qwen3.5:4b)
LM Studio: URL http://localhost:1234/v1    (modelo = identificador mostrado no LM Studio)
Uso: python chat_compat_openai.py http://localhost:11434/v1 qwen3.5:4b "Explique o IPCA em duas frases." """
import sys

from openai import OpenAI

url, modelo = sys.argv[1], sys.argv[2]
texto = " ".join(sys.argv[3:]) or "Explique o IPCA em duas frases."

cliente = OpenAI(base_url=url, api_key="local")   # servidores locais ignoram a chave, mas a biblioteca exige uma
resposta = cliente.chat.completions.create(
    model=modelo,
    messages=[{"role": "user", "content": texto}],
)
print(resposta.choices[0].message.content)
