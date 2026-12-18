"""6.13: o mesmo tipo de pedido na camada grátis do Gemini, com o SDK google-genai.

Antes: crie uma chave em aistudio.google.com/api-keys e grave na variável de ambiente
do usuário GEMINI_API_KEY (pela tela do Windows, como no capítulo 1.5).
"""
from google import genai

client = genai.Client()  # lê GEMINI_API_KEY

interacao = client.interactions.create(
    model="gemini-3.1-flash-lite",
    system_instruction="Você é um tutor de macroeconomia. Responda em português, em 3 frases.",
    input="Por que o Copom sobe a Selic quando o IPCA está acima da meta?",
)

print(interacao.output_text)
