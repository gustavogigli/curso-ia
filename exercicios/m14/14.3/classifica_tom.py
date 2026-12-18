# Classifica o tom de trechos (duro, brando ou neutro) e compara com os rotulos manuais.
# Uso:  py classifica_tom.py --simular            (sem API, sem custo)
#       py classifica_tom.py trechos_exemplo.csv   (usa a API, Haiku 5.5)
import csv
import sys

PRECO_ENTRADA = 0.10   # US$ por milhao de tokens (Haiku 5.5, prompts ate 100 mil)
PRECO_SAIDA = 0.50
ROTULOS = ("duro", "brando", "neutro")

INSTRUCAO = (
    "Voce classifica o tom de politica monetaria de um trecho de comunicado. "
    "Responda com UMA palavra, sem pontuacao: duro (sinaliza juros altos ou alta), "
    "brando (sinaliza corte ou afrouxamento) ou neutro."
)


def ler_trechos(caminho):
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def extrair_rotulo(texto):
    palavra = texto.strip().lower().strip(".")
    return palavra if palavra in ROTULOS else "invalido"


def classificar_api(trecho):
    import anthropic
    client = anthropic.Anthropic()
    resposta = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2048,
        system=INSTRUCAO,
        messages=[{"role": "user", "content": trecho}],
    )
    texto = ""
    for bloco in resposta.content:
        if bloco.type == "text":
            texto += bloco.text
    return extrair_rotulo(texto), resposta.usage.input_tokens, resposta.usage.output_tokens


def classificar_simulado(trecho):
    # Regra boba so para testar o programa sem API: palavras-chave.
    t = trecho.lower()
    if "restritiv" in t or "elevar" in t or "risco de alta" in t:
        return "duro", 120, 5
    if "reducao" in t or "cortes" in t:
        return "brando", 120, 5
    return "neutro", 120, 5


def main():
    simular = "--simular" in sys.argv
    argumentos = [a for a in sys.argv[1:] if not a.startswith("--")]
    caminho = argumentos[0] if argumentos else "trechos_exemplo.csv"
    linhas = ler_trechos(caminho)

    acertos = 0
    tokens_in = 0
    tokens_out = 0
    for linha in linhas:
        if simular:
            previsto, t_in, t_out = classificar_simulado(linha["trecho"])
        else:
            previsto, t_in, t_out = classificar_api(linha["trecho"])
        tokens_in += t_in
        tokens_out += t_out
        certo = previsto == linha["rotulo_manual"]
        acertos += certo
        print(f"{linha['id']:>2} manual={linha['rotulo_manual']:<7} modelo={previsto:<7} {'ok' if certo else 'DIFERENTE'}")

    custo = (tokens_in * PRECO_ENTRADA + tokens_out * PRECO_SAIDA) / 1_000_000
    print(f"acerto: {acertos}/{len(linhas)} = {acertos / len(linhas):.0%}")
    print(f"tokens: {tokens_in} entrada, {tokens_out} saida; custo US$ {custo:.6f}")


main()
