"""7.1: o loop pensar, agir, observar, repetir, SEM API. Um 'modelo' de mentira decide por regras.

Versão reduzida da pergunta "qual foi a Selic média de 2025?": a média da meta em dois dias.
Os dados abaixo são valores reais da série 432 do SGS (meta da Selic) em dois dias.
"""

DADOS_SELIC = {  # dia -> meta da Selic (% a.a.)
    "2025-01-29": 12.25,
    "2025-01-30": 13.25,
}


def modelo_de_mentira(historico):
    """Olha o que já aconteceu e decide a próxima ação. É o papel do LLM."""
    observacoes = [h for h in historico if h["tipo"] == "observacao"]
    if len(observacoes) == 0:
        return {"acao": "buscar", "dia": "2025-01-29"}
    if len(observacoes) == 1:
        return {"acao": "buscar", "dia": "2025-01-30"}
    if len(observacoes) == 2:
        valores = [o["valor"] for o in observacoes]
        return {"acao": "calcular", "valores": valores}
    return {"acao": "responder", "texto": f"A média dos dois dias é {observacoes[-1]['valor']:.2f}% a.a."}


def executar(acao):
    """As 'ferramentas': o mundo que o agente consegue tocar."""
    if acao["acao"] == "buscar":
        return DADOS_SELIC[acao["dia"]]
    if acao["acao"] == "calcular":
        return sum(acao["valores"]) / len(acao["valores"])


def rodar(max_passos=6):
    historico = [{"tipo": "pergunta", "texto": "Qual a média da meta Selic em 29 e 30/01/2025?"}]
    for passo in range(1, max_passos + 1):
        acao = modelo_de_mentira(historico)  # pensar
        print(f"passo {passo}: ação = {acao}")
        if acao["acao"] == "responder":  # parar
            return acao["texto"]
        valor = executar(acao)  # agir
        print(f"         observação = {valor}")
        historico.append({"tipo": "observacao", "valor": valor})  # observar
    return "Parei: passos demais."


if __name__ == "__main__":
    print(rodar())
