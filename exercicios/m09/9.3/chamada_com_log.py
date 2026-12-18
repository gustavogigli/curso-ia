"""9.3: faz 3 chamadas pequenas ao Haiku 5.5 pelo registro.py e grava log_chamadas.jsonl.
Custo estimado: cerca de US$ 0,0005 no total (ver capítulo 9.3). Precisa de ANTHROPIC_API_KEY."""
import anthropic

from registro import chamar_com_log

client = anthropic.Anthropic()
PERGUNTAS = [
    "Em uma frase: o que é a taxa Selic?",
    "Em uma frase: o que mede o IPCA?",
    "Em uma frase: o que é o Copom?",
]

for pergunta in PERGUNTAS:
    resposta = chamar_com_log(
        client,
        tarefa="pergunta_curta",
        model="claude-haiku-5-5",
        max_tokens=1024,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": pergunta}],
    )
    texto = "".join(b.text for b in resposta.content if b.type == "text")
    print(texto.strip())
print("log gravado em log_chamadas.jsonl")
