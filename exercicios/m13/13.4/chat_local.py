"""13.4: conversa com um modelo servido pelo Ollama (porta 11434) usando so a biblioteca padrao.
Uso: python chat_local.py "Explique a taxa Selic em duas frases."
Variaveis opcionais: MODELO (padrao qwen3.5:4b), URL (padrao http://localhost:11434)."""
import json
import os
import sys
import urllib.request

URL = os.environ.get("URL", "http://localhost:11434")
MODELO = os.environ.get("MODELO", "qwen3.5:4b")


def pergunta(texto: str) -> str:
    corpo = {
        "model": MODELO,
        "messages": [{"role": "user", "content": texto}],
        "stream": False,
    }
    req = urllib.request.Request(
        URL + "/api/chat",
        data=json.dumps(corpo).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        resposta = json.loads(r.read().decode("utf-8"))
    return resposta["message"]["content"]


if __name__ == "__main__":
    texto = " ".join(sys.argv[1:]) or "Explique a taxa Selic em duas frases."
    try:
        print(pergunta(texto))
    except OSError as e:
        print(f"Não consegui falar com o Ollama em {URL}: {e}")
        print("Confira se o aplicativo está aberto (ícone na bandeja) e rode: ollama list")
        sys.exit(1)
