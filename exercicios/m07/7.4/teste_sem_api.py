"""7.4: testa os cinco padrões SEM chamar a API. Um cliente falso responde conforme o prompt."""
from types import SimpleNamespace as NS

import padroes


class MensagensFalsas:
    def __init__(self):
        self.chamadas = 0
        self.rodadas_critica = 0

    def create(self, **argumentos):
        self.chamadas += 1
        prompt = argumentos["messages"][0]["content"]
        if "Extraia do release" in prompt:
            texto = "Receita líquida: 4.820 | 4.310\nLucro líquido: 612 | 540"
        elif "Classifique o documento" in prompt:
            texto = "fato_relevante"
        elif "Quebre a análise" in prompt:
            texto = 'Aqui está: ["crescimento", "endividamento"]'
        elif "Confira o resumo" in prompt:
            self.rodadas_critica += 1
            texto = "O lucro está errado." if self.rodadas_critica == 1 else "APROVADO"
        else:
            texto = "texto de teste"
        return NS(content=[NS(type="text", text=texto)], usage=NS(input_tokens=600, output_tokens=300))


falso = MensagensFalsas()
padroes.client = NS(messages=falso)

saida, custo = padroes.encadeamento(padroes.ler("release.txt"))
assert saida == "texto de teste" and falso.chamadas == 2
assert abs(custo - 2 * 0.00021) < 1e-9, custo
print("encadeamento: ok (2 chamadas)")

falso.chamadas = 0
saida, _ = padroes.roteamento(padroes.ler("fato_relevante.txt"))
assert saida.startswith("[rota: fato_relevante]") and falso.chamadas == 2
print("roteamento: ok (2 chamadas)")

falso.chamadas = 0
saida, _ = padroes.paralelo(padroes.ler("release.txt"))
assert falso.chamadas == 3 and saida.count("* ") == 3
print("paralelo: ok (3 chamadas)")

falso.chamadas = 0
saida, _ = padroes.orquestrador(padroes.ler("release.txt"))
assert falso.chamadas == 4, falso.chamadas  # plano + 2 trabalhadores + síntese
print("orquestrador: ok (4 chamadas)")

falso.chamadas = 0
saida, _ = padroes.avaliador(padroes.ler("release.txt"))
assert falso.chamadas == 4, falso.chamadas  # gera, critica, reescreve, critica (aprova)
print("avaliador: ok (4 chamadas)")
