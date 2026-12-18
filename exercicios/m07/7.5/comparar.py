"""7.5: o agente do 7.3 em três versões: simples, com plano explícito e com plano + revisão.

Mede acerto e custo em 5 perguntas, cada uma repetida 2 vezes.
Custo estimado (Haiku 5.5): 5 perguntas x 3 versões x 2 repetições = 30 execuções de ~3 chamadas,
cada chamada ~1.200 tokens de entrada e ~300 de saída: (1.200 x 0,10 + 300 x 0,50) / 1.000.000 = US$ 0,00027.
30 x 3 x 0,00027 = ~US$ 0,03 (a versão com revisão acrescenta mais 1 chamada por execução).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.3"))  # acha o agente.py do 7.3
import agente  # noqa: E402

REPETICOES = 2

# (pergunta, textos que a resposta certa deve conter; vírgula decimal é trocada por ponto antes de comparar)
PERGUNTAS = [
    ("No arquivo release_exemplo.txt, qual foi o crescimento percentual do lucro líquido do 3T26 sobre o 3T25?", ["13.3"]),
    ("No arquivo release_exemplo.txt, qual foi a margem líquida (lucro líquido / receita líquida) do 3T26, em %?", ["12.7"]),
    ("No arquivo release_exemplo.txt, qual foi o crescimento percentual da receita líquida do 3T26 sobre o 3T25?", ["11.8"]),
    ("Qual era a meta da Selic em 29/01/2025 e em 30/01/2025 (série 432 do SGS)?", ["12.25", "13.25"]),
    ("No release_exemplo.txt, qual a dívida líquida dividida pelo EBITDA ajustado do trimestre multiplicado por 4?", ["1.22"]),
]

SISTEMA_PLANO = agente.SISTEMA + (
    " Antes de usar qualquer ferramenta, escreva um PLANO numerado e curto: quais dados você precisa, "
    "de qual ferramenta, e qual conta fará no fim. Depois execute o plano passo a passo."
)

PEDIDO_REVISAO = (
    "Revise a sua resposta: confira cada número contra o que as ferramentas devolveram e refaça as contas "
    "de cabeça. Se houver erro, corrija. Responda com a versão final completa."
)


def acertou(resposta, esperados):
    texto = resposta.replace(",", ".")
    return all(item in texto for item in esperados)


def versao_simples(pergunta):
    resposta = agente.rodar_agente(pergunta)
    return resposta, agente.ULTIMO["custo"]


def versao_plano(pergunta):
    resposta = agente.rodar_agente(pergunta, sistema=SISTEMA_PLANO)
    return resposta, agente.ULTIMO["custo"]


def versao_plano_e_revisao(pergunta):
    historico = []
    agente.rodar_agente(pergunta, sistema=SISTEMA_PLANO, historico=historico)
    custo = agente.ULTIMO["custo"]
    historico.append({"role": "user", "content": PEDIDO_REVISAO})
    client = agente.criar_cliente()
    revisao = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=4096,
        system=SISTEMA_PLANO,
        tools=agente.FERRAMENTAS,
        tool_choice={"type": "none"},  # a revisão não deve chamar ferramentas
        messages=historico,
    )
    custo += agente.custo_da_chamada("claude-haiku-5-5", revisao.usage)
    return agente.texto_da_resposta(revisao), custo


VERSOES = {"simples": versao_simples, "plano": versao_plano, "plano+revisao": versao_plano_e_revisao}

if __name__ == "__main__":
    placar = {nome: {"acertos": 0, "custo": 0.0} for nome in VERSOES}
    for pergunta, esperados in PERGUNTAS:
        for nome, funcao in VERSOES.items():
            for _ in range(REPETICOES):
                resposta, custo = funcao(pergunta)
                placar[nome]["custo"] += custo
                placar[nome]["acertos"] += acertou(resposta, esperados)
    total = len(PERGUNTAS) * REPETICOES
    print("\n=== RESULTADO ===")
    for nome, dados in placar.items():
        print(f"{nome:15} acertos {dados['acertos']}/{total}  custo US$ {dados['custo']:.4f}")
