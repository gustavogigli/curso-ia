"""6.12: uma função que chama a API com novas tentativas, espera crescente e checagem do final."""
import random
import time

import anthropic

client = anthropic.Anthropic(max_retries=0)  # desliga as tentativas do SDK: as nossas aparecem


def chamar_com_tentativas(pergunta, tentativas=5):
    espera = 1.0  # segundos
    for numero in range(1, tentativas + 1):
        try:
            resposta = client.messages.create(
                model="claude-haiku-5-5",
                max_tokens=2048,
                messages=[{"role": "user", "content": pergunta}],
            )
        except anthropic.EnforcedSpendLimitReachedError:
            # Limite de gasto do mês: esperar não adianta.
            raise SystemExit("Limite de gastos do mês atingido. Veja o Console.")
        except anthropic.RateLimitError as erro:
            print(f"tentativa {numero}: limite de taxa (429), id {erro.request_id}")
            sugerido = erro.response.headers.get("retry-after")
            if sugerido:
                espera = float(sugerido)
        except anthropic.APIConnectionError:
            print(f"tentativa {numero}: falha de conexão")
        except anthropic.APIStatusError as erro:
            if erro.status_code < 500:
                raise  # erro nosso (400, 401, 403, 404): repetir não resolve
            print(f"tentativa {numero}: erro {erro.status_code} ({erro.type})")
        else:
            if resposta.stop_reason == "max_tokens":
                raise RuntimeError("Resposta cortada: aumente max_tokens.")
            if resposta.stop_reason == "refusal":
                raise RuntimeError("O modelo recusou o pedido: reformule ou troque de modelo.")
            return resposta

        if numero == tentativas:
            break
        pausa = espera + random.uniform(0, 0.5 * espera)  # jitter: um pouco de aleatoriedade
        print(f"  esperando {pausa:.1f} s")
        time.sleep(pausa)
        espera = min(espera * 2, 30.0)

    raise RuntimeError("Desisti depois de várias tentativas.")


if __name__ == "__main__":
    resposta = chamar_com_tentativas("Em uma frase, o que é o Copom?")
    print("".join(b.text for b in resposta.content if b.type == "text"))
