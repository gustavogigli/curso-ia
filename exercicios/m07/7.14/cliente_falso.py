"""Cliente falso da Messages API, no formato real (objetos `anthropic.types.Message`).

Serve para testar agentes sem chave e sem gastar nada. Você escreve uma função `roteiro(sistema, mensagens, ferramentas)`
que devolve o que o "modelo" diria, e o ClienteFalso embrulha isso numa resposta com `usage` plausível
(tokens de entrada estimados pelo tamanho do pedido: cerca de 1 token a cada 3,5 caracteres).

    base.criar_cliente = lambda: ClienteFalso(meu_roteiro)   # troca o cliente do agente do 7.3
"""
import json
from types import SimpleNamespace

from anthropic.types import Message, TextBlock, ToolUseBlock, Usage

_contador = {"n": 0}


def texto(conteudo: str) -> list:
    """Resposta final em texto."""
    return [TextBlock(type="text", text=conteudo)]


def usar(nome: str, entrada: dict) -> list:
    """Pedido de ferramenta (um bloco tool_use)."""
    _contador["n"] += 1
    return [ToolUseBlock(type="tool_use", id=f"toolu_falso_{_contador['n']}", name=nome, input=entrada)]


def _texto_do_pedido(sistema, ferramentas, mensagens) -> str:
    def limpo(obj):
        if hasattr(obj, "model_dump"):
            return obj.model_dump()
        return str(obj)

    return json.dumps({"s": sistema, "t": ferramentas, "m": mensagens}, default=limpo, ensure_ascii=False)


class _Mensagens:
    def __init__(self, roteiro):
        self.roteiro = roteiro
        self.chamadas = []

    def create(self, **kwargs):
        sistema = kwargs.get("system", "")
        mensagens = kwargs["messages"]
        ferramentas = kwargs.get("tools", [])
        self.chamadas.append(kwargs)
        blocos = self.roteiro(sistema, mensagens, ferramentas)
        entrada = int(len(_texto_do_pedido(sistema, ferramentas, mensagens)) / 3.5)
        saida = max(8, int(len(json.dumps([b.model_dump() for b in blocos], ensure_ascii=False)) / 3.5))
        usa_ferramenta = any(b.type == "tool_use" for b in blocos)
        return Message(
            id="msg_falso",
            type="message",
            role="assistant",
            model=kwargs.get("model", "claude-haiku-5-5"),
            content=blocos,
            stop_reason="tool_use" if usa_ferramenta else "end_turn",
            stop_sequence=None,
            usage=Usage(input_tokens=entrada, output_tokens=saida),
        )


class ClienteFalso:
    def __init__(self, roteiro):
        self.messages = _Mensagens(roteiro)

    @property
    def chamadas(self):
        return self.messages.chamadas


def ultimo_resultado_de_ferramenta(mensagens: list):
    """Devolve o texto do tool_result mais recente (ou None)."""
    for mensagem in reversed(mensagens):
        if mensagem["role"] == "user" and isinstance(mensagem["content"], list):
            for bloco in mensagem["content"]:
                if isinstance(bloco, dict) and bloco.get("type") == "tool_result":
                    return bloco["content"]
    return None


def contar_resultados(mensagens: list) -> int:
    n = 0
    for mensagem in mensagens:
        if mensagem["role"] == "user" and isinstance(mensagem["content"], list):
            n += sum(1 for b in mensagem["content"] if isinstance(b, dict) and b.get("type") == "tool_result")
    return n


# Para quem quiser inspecionar sem importar o anthropic: uma "resposta" simples.
def resposta_simples(conteudo: str):
    return SimpleNamespace(content=texto(conteudo))
