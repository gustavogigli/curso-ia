"""7.11: testa o subagente em Python SEM chamar a API. Um modelo falso faz o papel do principal e do subagente."""
from types import SimpleNamespace as NS

import subagente_python as sp

agente = sp.agente
contextos = {"principal": [], "sub": []}
VALORES = {"release_A.txt": ("4820", "612"), "release_B.txt": ("2310", "129"), "release_C.txt": ("1250", "110")}


class MensagensFalsas:
    def __init__(self):
        self.chamadas = 0

    def create(self, **argumentos):
        nomes = {t["name"] for t in argumentos["tools"]}
        mensagens = argumentos["messages"]
        tamanho = sum(len(str(m["content"])) for m in mensagens)
        uso = NS(input_tokens=tamanho // 3, output_tokens=40)
        self.chamadas += 1
        if "delegar_leitura" in nomes:  # agente principal
            contextos["principal"].append(tamanho)
            feitos = sum(1 for m in mensagens if m["role"] == "user" and isinstance(m["content"], list))
            if feitos < 3:
                nome = f"release_{'ABC'[feitos]}.txt"
                bloco = NS(type="tool_use", id=f"p{feitos}", name="delegar_leitura",
                           input={"arquivo": nome, "o_que_extrair": "receita e lucro"})
                return NS(content=[bloco], stop_reason="tool_use", usage=uso)
            return NS(content=[NS(type="text", text="Receita 8.380 e lucro 851 (R$ milhões).")], stop_reason="end_turn", usage=uso)
        contextos["sub"].append(tamanho)  # subagente: lê o arquivo e resume
        if len(mensagens) == 1:
            nome = mensagens[0]["content"].split("\n")[0].replace("Arquivo: ", "")
            bloco = NS(type="tool_use", id="s1", name="ler_arquivo", input={"nome": nome})
            return NS(content=[bloco], stop_reason="tool_use", usage=uso)
        nome = mensagens[0]["content"].split("\n")[0].replace("Arquivo: ", "")
        receita, lucro = VALORES[nome]
        return NS(content=[NS(type="text", text=f"Receita líquida: R$ {receita} milhões. Lucro líquido: R$ {lucro} milhões.")],
                  stop_reason="end_turn", usage=uso)


falso = MensagensFalsas()
agente.criar_cliente = lambda: NS(messages=falso)
resposta = agente.rodar_agente(sp.PERGUNTA, sistema=sp.SISTEMA_PRINCIPAL,
                               ferramentas=[sp.DELEGAR, agente.FERRAMENTAS[0]], executor=sp.executor)
assert "8.380" in resposta
assert agente.ULTIMO["passos"] == 4, agente.ULTIMO["passos"]  # 3 delegações + resposta final
assert max(contextos["sub"]) > 5000  # o subagente carregou o arquivo inteiro...
assert max(contextos["principal"]) < 2000, contextos["principal"]  # ...o principal só viu os resumos
print("contexto do principal (caracteres):", contextos["principal"])
print("contexto do subagente (caracteres):", contextos["sub"])
print("ok")
