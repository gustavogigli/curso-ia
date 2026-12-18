"""13.5: manda uma imagem ou um PDF ao Claude Haiku 5.5 e pede os dados em JSON.
Uso: python ler_documento.py arquivo.pdf "Extraia a receita e o lucro liquido de cada trimestre."
Precisa de ANTHROPIC_API_KEY na variavel de ambiente (capitulo 6.3). Custo: veja o capitulo 13.5."""
import base64
import mimetypes
import sys

import anthropic

MODELO = "claude-haiku-5-5"


def montar_conteudo(caminho: str, instrucao: str) -> list:
    """Monta a lista de blocos: o arquivo PRIMEIRO, o texto depois (a documentacao recomenda)."""
    tipo, _ = mimetypes.guess_type(caminho)
    with open(caminho, "rb") as f:
        dados = base64.standard_b64encode(f.read()).decode("ascii")
    if tipo == "application/pdf":
        bloco = {"type": "document", "source": {"type": "base64", "media_type": tipo, "data": dados}}
    elif tipo in ("image/jpeg", "image/png", "image/gif", "image/webp"):
        bloco = {"type": "image", "source": {"type": "base64", "media_type": tipo, "data": dados}}
    else:
        raise ValueError(f"tipo nao suportado: {tipo}")
    return [bloco, {"type": "text", "text": instrucao}]


def custo_usd(uso) -> float:
    return (uso.input_tokens * 0.10 + uso.output_tokens * 0.50) / 1_000_000


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit('Uso: python ler_documento.py arquivo "instrucao"')
    cliente = anthropic.Anthropic()
    resposta = cliente.messages.create(
        model=MODELO,
        max_tokens=1500,
        messages=[{"role": "user", "content": montar_conteudo(sys.argv[1], sys.argv[2])}],
    )
    print(resposta.content[-1].text)
    print(f"\ntokens: {resposta.usage.input_tokens} entrada, {resposta.usage.output_tokens} saida, "
          f"custo US$ {custo_usd(resposta.usage):.6f}")
