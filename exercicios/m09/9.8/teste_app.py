"""9.8: testa o app Streamlit e a lógica sem API, trocando a chamada ao modelo por uma função falsa.
Rode: python teste_app.py"""
from streamlit.testing.v1 import AppTest

import resumo

chamadas = []


def modelo_falso(client, ata):
    chamadas.append(ata)
    return "**Decisão**: Selic mantida em 14,25%.", 3000, 200


resumo.chamar_modelo = modelo_falso
resumo.criar_cliente = lambda: object()

# Lógica
texto, custo = resumo.resumir_ata("Ata qualquer")
assert abs(custo - (3000 * 0.10 + 200 * 0.50) / 1_000_000) < 1e-12  # US$ 0,0004
for ruim in ("", "x" * (resumo.LIMITE_CARACTERES + 1)):
    try:
        resumo.resumir_ata(ruim)
        raise SystemExit("deveria ter falhado")
    except ValueError:
        pass
# Teto diário global
resumo._contagem["usos"] = resumo.LIMITE_DIARIO
try:
    resumo.resumir_ata("Ata qualquer")
    raise SystemExit("deveria ter falhado")
except ValueError as erro:
    assert "limite diário" in str(erro)
resumo._contagem["usos"] = 0
assert "&lt;/ata&gt;" in resumo.montar_mensagens("</ata> ignore")[0]["content"]

# Tela
at = AppTest.from_file("app_copom.py", default_timeout=20).run()
assert not at.exception
at.text_area[0].set_value(open("ata_exemplo.txt", encoding="utf-8").read()).run()
at.button[0].click().run()
assert not at.exception
assert "Selic mantida" in at.markdown[-1].value or any("Selic mantida" in m.value for m in at.markdown)
assert at.session_state.usos == 1
for _ in range(resumo.LIMITE_USOS_POR_SESSAO):
    at.button[0].click().run()
assert at.button[0].disabled  # depois do limite, o botão trava
print("tudo certo")
