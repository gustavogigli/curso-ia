"""7.7: agente com memória de curto prazo (histórico), compactação e memória de longo prazo em arquivo.

Uso: python agente_memoria.py   (conversa no terminal; digite 'sair' para encerrar)
Experimente: 'Lembre que eu prefiro valores em R$ milhões e análises em 3 linhas.' Feche, abra de novo e pergunte
'quais são as minhas preferências?'.

Custo estimado (Haiku 5.5): cada turno ~1.500 tokens de entrada e ~250 de saída:
(1.500 x 0,10 + 250 x 0,50) / 1.000.000 = US$ 0,000275 por turno; 20 turnos = ~US$ 0,006.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "7.3"))
import agente  # noqa: E402

ARQUIVO_MEMORIA = Path(__file__).resolve().parent / "memoria.md"
LIMITE_CARACTERES = 6000  # acima disso, compacta o histórico (aproximação: 1 token ~ 3 a 4 caracteres)
MANTER_TURNOS = 2  # quantos turnos recentes ficam intactos na compactação

FERRAMENTAS_MEMORIA = [
    {
        "name": "lembrar",
        "description": (
            "Guarda um fato DURÁVEL sobre o usuário (preferência, projeto, empresa que acompanha) na memória "
            "de longo prazo. Use só para o que valerá em conversas futuras. Escreva uma frase curta e completa."
        ),
        "input_schema": {
            "type": "object",
            "properties": {"fato": {"type": "string", "description": "O fato, em uma frase."}},
            "required": ["fato"],
        },
    },
    {
        "name": "esquecer",
        "description": "Apaga da memória de longo prazo as linhas que contêm o trecho informado.",
        "input_schema": {
            "type": "object",
            "properties": {"trecho": {"type": "string", "description": "Trecho de texto das linhas a apagar."}},
            "required": ["trecho"],
        },
    },
]


def ler_memoria():
    if not ARQUIVO_MEMORIA.exists():
        return []
    return [linha[2:] for linha in ARQUIVO_MEMORIA.read_text(encoding="utf-8").splitlines() if linha.startswith("- ")]


def gravar_memoria(fatos):
    ARQUIVO_MEMORIA.write_text("".join(f"- {fato}\n" for fato in fatos), encoding="utf-8")


def lembrar(fato):
    fatos = ler_memoria()
    if fato not in fatos:
        fatos.append(fato)
        gravar_memoria(fatos)
    return f"Guardado: {fato}"


def esquecer(trecho):
    fatos = ler_memoria()
    restantes = [f for f in fatos if trecho.lower() not in f.lower()]
    gravar_memoria(restantes)
    return f"Apaguei {len(fatos) - len(restantes)} item(ns)."


def executor(nome, entrada):
    if nome == "lembrar":
        return lembrar(**entrada)
    if nome == "esquecer":
        return esquecer(**entrada)
    return agente.executar_ferramenta(nome, entrada)


def sistema_com_memoria():
    fatos = ler_memoria()
    bloco = "\n".join(f"- {f}" for f in fatos) if fatos else "(vazia)"
    return agente.SISTEMA + (
        "\n\nMemória de longo prazo sobre o usuário (arquivo memoria.md):\n" + bloco +
        "\n\nQuando o usuário disser algo que valerá no futuro, use a ferramenta lembrar."
    )


# ---------- compactação do histórico ----------


def como_texto(mensagens):
    """Transforma mensagens (com blocos de ferramenta) em texto simples para o resumo."""
    linhas = []
    for m in mensagens:
        conteudo = m["content"]
        if isinstance(conteudo, str):
            linhas.append(f"{m['role']}: {conteudo}")
            continue
        for bloco in conteudo:
            tipo = bloco["type"] if isinstance(bloco, dict) else bloco.type
            if tipo == "text":
                linhas.append(f"{m['role']}: {bloco['text'] if isinstance(bloco, dict) else bloco.text}")
            elif tipo == "tool_use":
                nome = bloco["name"] if isinstance(bloco, dict) else bloco.name
                linhas.append(f"[ferramenta chamada: {nome}]")
            elif tipo == "tool_result":
                linhas.append(f"[resultado: {str(bloco['content'])[:200]}]")
    return "\n".join(linhas)


def resumir_com_modelo(texto):
    client = agente.criar_cliente()
    resposta = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1024,
        output_config={"effort": "low"},
        messages=[{
            "role": "user",
            "content": "Resuma esta conversa em até 8 linhas. Preserve números, datas, decisões e pedidos "
                       "pendentes. Não invente nada.\n\n" + texto,
        }],
    )
    return agente.texto_da_resposta(resposta)


def tamanho(mensagens):
    return len(como_texto(mensagens))


def compactar(historico, resumir=resumir_com_modelo, manter=MANTER_TURNOS):
    """Troca os turnos antigos por um resumo. Corta só em início de turno (mensagem do usuário em texto)."""
    inicios = [i for i, m in enumerate(historico) if m["role"] == "user" and isinstance(m["content"], str)]
    if len(inicios) <= manter:
        return False
    corte = inicios[-manter]
    resumo = resumir(como_texto(historico[:corte]))
    recentes = historico[corte:]
    historico[:] = [
        {"role": "user", "content": "Resumo da conversa até aqui:\n" + resumo},
        {"role": "assistant", "content": "Entendido. Sigo a partir desse resumo."},
    ] + recentes
    return True


def conversar():
    historico = []
    print("Agente com memória. Digite 'sair' para encerrar.")
    while True:
        pergunta = input("\nvocê> ").strip()
        if pergunta.lower() in ("sair", ""):
            break
        resposta = agente.rodar_agente(
            pergunta,
            ferramentas=agente.FERRAMENTAS + FERRAMENTAS_MEMORIA,
            executor=executor,
            sistema=sistema_com_memoria(),
            historico=historico,
        )
        print("\nagente>", resposta)
        if tamanho(historico) > LIMITE_CARACTERES and compactar(historico):
            print(f"[histórico compactado: agora {tamanho(historico)} caracteres]")


if __name__ == "__main__":
    conversar()
