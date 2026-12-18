# Capítulo 10.7: erros e exceções. Rode com: python erros.py
import json
import time


class SerieVazia(Exception):
    """A série veio sem nenhum ponto."""


def converter_valor(texto):
    """Converte '13,75' ou '13.75' em float; levanta ValueError se não der."""
    try:
        return float(texto.strip().replace(",", "."))
    except AttributeError:
        raise ValueError(f"esperava texto, recebi {type(texto).__name__}") from None
    except ValueError:
        raise ValueError(f"valor inválido: {texto!r}") from None


def ultimo_valor(pontos):
    if not pontos:
        raise SerieVazia("sem pontos")
    return converter_valor(pontos[-1]["valor"])


# 1) try / except / else / finally
for entrada in ["13,75", "abc", None]:
    try:
        resultado = converter_valor(entrada)
    except ValueError as erro:
        print("erro tratado:", erro)
    else:
        print("ok:", resultado)
    finally:
        print("  (finally roda sempre)")

# 2) exceção própria
try:
    ultimo_valor([])
except SerieVazia as erro:
    print("SerieVazia:", erro)

# 3) KeyError e a alternativa .get
resposta = {"data": "01/06/2025"}
try:
    resposta["valor"]
except KeyError as erro:
    print("KeyError, chave ausente:", erro)
print(resposta.get("valor", "sem valor"))

# 4) JSON quebrado
try:
    json.loads("{valor: 1}")
except json.JSONDecodeError as erro:
    print("JSON inválido:", erro.msg, "na posição", erro.pos)

# 5) tentar de novo com espera (o padrão do capítulo 6.12)
chamadas = {"n": 0}


def servico_instavel():
    chamadas["n"] += 1
    if chamadas["n"] < 3:
        raise ConnectionError("falha de rede")
    return "dados"


for tentativa in range(1, 5):
    try:
        print("resultado:", servico_instavel())
        break
    except ConnectionError as erro:
        espera = 0.01 * 2 ** tentativa
        print(f"tentativa {tentativa} falhou ({erro}); esperando {espera:.2f}s")
        time.sleep(espera)

# 6) o erro que você NÃO tratou mostra o traceback
def dividir(a, b):
    return a / b

print(dividir(10, 4))
dividir(10, 0)
