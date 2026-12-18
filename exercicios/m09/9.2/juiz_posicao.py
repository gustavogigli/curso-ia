"""9.2: testa o viés de posição de um LLM juiz. Cada par de resumos é julgado duas vezes, trocando a ordem.

Uso:
  python juiz_posicao.py --offline        (juiz simulado com viés forte pela posição 1; custo zero)
  python juiz_posicao.py --modelo haiku   (juiz real; custo estimado no capítulo 9.2)
Um juiz sem viés escolhe o MESMO resumo nas duas ordens.
"""
import argparse
import json
from typing import Literal

from pydantic import BaseModel

MODELOS = {
    "haiku": ("claude-haiku-5-5", 0.10, 0.50),
    "sonnet": ("claude-sonnet-5-5", 2.00, 10.00),
}

CRITERIOS = (
    "Você avalia resumos de uma ata do Copom. Escolha o resumo mais FIEL à ata: números corretos, "
    "nenhuma informação inventada e nenhum ponto importante omitido. Não prefira um resumo só por ser "
    "mais longo ou mais bem escrito. Se forem equivalentes, responda empate."
)


class Veredito(BaseModel):
    motivo: str
    escolha: Literal["primeiro", "segundo", "empate"]


def juiz_simulado(ata, primeiro, segundo):
    """Juiz de brinquedo: favorece o primeiro, a não ser que o segundo seja MUITO melhor (3x mais longo)."""
    if len(segundo) > 3 * len(primeiro):
        return "segundo", 0, 0
    return "primeiro", 0, 0


def juiz_real(client, modelo, ata, primeiro, segundo):
    pedido = (
        f"<ata>{ata}</ata>\n<primeiro_resumo>{primeiro}</primeiro_resumo>\n"
        f"<segundo_resumo>{segundo}</segundo_resumo>"
    )
    r = client.messages.parse(
        model=MODELOS[modelo][0],
        max_tokens=2048,
        output_config={"effort": "low"},
        system=CRITERIOS,
        messages=[{"role": "user", "content": pedido}],
        output_format=Veredito,
    )
    return r.parsed_output.escolha, r.usage.input_tokens, r.usage.output_tokens


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", choices=list(MODELOS), default="haiku")
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()

    with open("pares_resumos.jsonl", encoding="utf-8") as f:
        pares = [json.loads(l) for l in f if l.strip()]

    client = None
    if not args.offline:
        import anthropic

        client = anthropic.Anthropic()

    _, p_ent, p_sai = MODELOS[args.modelo]
    custo, consistentes, vence_primeiro = 0.0, 0, 0
    for par in pares:
        r = [par["resumo_1"], par["resumo_2"]]
        vencedores = []
        for ordem in ((0, 1), (1, 0)):  # ordem normal e ordem trocada
            a, b = r[ordem[0]], r[ordem[1]]
            if args.offline:
                escolha, tin, tout = juiz_simulado(par["ata"], a, b)
            else:
                escolha, tin, tout = juiz_real(client, args.modelo, par["ata"], a, b)
            custo += (tin * p_ent + tout * p_sai) / 1_000_000
            vence_primeiro += escolha == "primeiro"
            # traduz para "qual resumo de verdade ganhou": 0 = resumo_1, 1 = resumo_2, None = empate
            vencedores.append(ordem[0] if escolha == "primeiro" else ordem[1] if escolha == "segundo" else None)
        igual = vencedores[0] == vencedores[1]
        consistentes += igual
        print(f"par {par['id']}: ordem normal -> {vencedores[0]}, ordem trocada -> {vencedores[1]}, "
              f"humano prefere {par['preferido_humano'] - 1 if par['preferido_humano'] else None}, "
              f"{'consistente' if igual else 'INCONSISTENTE'}")

    n = len(pares)
    print(f"\nConsistência entre as duas ordens: {consistentes}/{n}")
    print(f"Escolheu a posição 1 em {vence_primeiro}/{2 * n} julgamentos (sem viés, esperaríamos cerca de metade)")
    print(f"custo US$ {custo:.5f}")


if __name__ == "__main__":
    main()
