"""7.8: testa os cortes de contexto SEM chamar a API (cliente falso que conta o tamanho do histórico)."""
from types import SimpleNamespace as NS

import medir_contexto as mc

agente = mc.agente
mc.gerar_arquivos()


def bloco_ferramenta(i, nome, entrada):
    return NS(type="tool_use", id=i, name=nome, input=entrada)


class MensagensFalsas:
    """Pede ler os três arquivos (um por passo) e depois responde. Guarda o tamanho do histórico a cada passo."""

    def __init__(self):
        self.tamanhos = []
        self.passo = 0
        self.argumentos = []

    def create(self, **argumentos):
        self.argumentos.append(sorted(argumentos))
        self.passo += 1
        self.tamanhos.append(sum(len(str(m["content"])) for m in argumentos["messages"]))
        uso = NS(input_tokens=self.tamanhos[-1] // 3, output_tokens=50)
        if self.passo <= 3:
            nome = f"release_{'ABC'[self.passo - 1]}.txt"
            return NS(content=[bloco_ferramenta(f"t{self.passo}", "ler_arquivo", {"nome": nome})], stop_reason="tool_use", usage=uso)
        return NS(content=[NS(type="text", text="Receita 8.380 e lucro 851.")], stop_reason="end_turn", usage=uso)


def rodar(**extras):
    falso = MensagensFalsas()
    agente.criar_cliente = lambda: NS(messages=falso)
    agente.rodar_agente(mc.PERGUNTA, sistema=mc.SISTEMA, **extras)
    return falso


base = rodar()
limpo = rodar(preparar=mc.limpar_resultados_antigos)
cache = rodar(cache=True)
assert limpo.tamanhos[-1] < base.tamanhos[-1] * 0.6, (limpo.tamanhos, base.tamanhos)
assert "cache_control" in cache.argumentos[0] and "cache_control" not in base.argumentos[0]
print("tamanho do histórico por passo, base  :", base.tamanhos)
print("tamanho do histórico por passo, limpar:", limpo.tamanhos)
assert "8380" not in mc.buscar_no_arquivo("release_A.txt", "lucro")
assert "Lucro líquido do trimestre: R$ 612" in mc.buscar_no_arquivo("release_A.txt", "lucro líquido")
print("ok")
