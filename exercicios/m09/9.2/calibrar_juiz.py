"""9.2: compara os rótulos de um LLM juiz com os de um humano (concordância, kappa de Cohen, sensibilidade).

Uso: python calibrar_juiz.py rotulos_exemplo.csv
O CSV tem as colunas id,humano,juiz com os valores pass ou fail. Não chama API: custo zero.
"""
import csv
import math
import sys


def kappa_cohen(vp_vp, vp_vf, vf_vp, vf_vf):
    """Argumentos: humano pass e juiz pass, humano pass e juiz fail, humano fail e juiz pass, ambos fail."""
    n = vp_vp + vp_vf + vf_vp + vf_vf
    p_o = (vp_vp + vf_vf) / n
    humano_pass = (vp_vp + vp_vf) / n
    juiz_pass = (vp_vp + vf_vp) / n
    p_e = humano_pass * juiz_pass + (1 - humano_pass) * (1 - juiz_pass)
    return p_o, p_e, (p_o - p_e) / (1 - p_e)


def main():
    arquivo = sys.argv[1] if len(sys.argv) > 1 else "rotulos_exemplo.csv"
    with open(arquivo, encoding="utf-8", newline="") as f:
        linhas = list(csv.DictReader(f))
    n = len(linhas)
    c = {("pass", "pass"): 0, ("pass", "fail"): 0, ("fail", "pass"): 0, ("fail", "fail"): 0}
    for l in linhas:
        c[(l["humano"], l["juiz"])] += 1

    p_o, p_e, kappa = kappa_cohen(c[("pass", "pass")], c[("pass", "fail")], c[("fail", "pass")], c[("fail", "fail")])
    sens = c[("pass", "pass")] / (c[("pass", "pass")] + c[("pass", "fail")])
    espec = c[("fail", "fail")] / (c[("fail", "fail")] + c[("fail", "pass")])
    ep = math.sqrt(p_o * (1 - p_o) / n)

    print(f"Itens: {n}")
    print("                juiz=pass  juiz=fail")
    print(f"humano=pass     {c[('pass','pass')]:>9}  {c[('pass','fail')]:>9}")
    print(f"humano=fail     {c[('fail','pass')]:>9}  {c[('fail','fail')]:>9}")
    print(f"Concordância observada p_o = {p_o:.3f}  (EP {ep:.3f}; IC95 aprox. [{p_o-1.96*ep:.3f}; {p_o+1.96*ep:.3f}])")
    print(f"Concordância ao acaso  p_e = {p_e:.3f}")
    print(f"Kappa de Cohen = {kappa:.3f}")
    print(f"Sensibilidade (juiz acerta quando humano diz pass) = {sens:.3f}")
    print(f"Especificidade (juiz acerta quando humano diz fail) = {espec:.3f}")

    # Correção de Rogan-Gladen: estima a taxa real de pass a partir da taxa que o juiz mede.
    for observado in (0.70, 0.90):
        corrigido = (observado + espec - 1) / (sens + espec - 1)
        print(f"Se o juiz aprova {observado:.0%} dos itens novos, a taxa real estimada é {corrigido:.1%}")


if __name__ == "__main__":
    main()
