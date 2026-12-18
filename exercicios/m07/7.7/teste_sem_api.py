"""7.7: testa memória em arquivo e compactação sem chamar a API."""
import agente_memoria as am

am.ARQUIVO_MEMORIA = am.Path(__file__).resolve().parent / "memoria_teste.md"
if am.ARQUIVO_MEMORIA.exists():
    am.ARQUIVO_MEMORIA.unlink()

print(am.lembrar("Prefere valores em R$ milhões."))
print(am.lembrar("Acompanha a empresa MODL3."))
print(am.lembrar("Prefere valores em R$ milhões."))  # repetido: não duplica
assert am.ler_memoria() == ["Prefere valores em R$ milhões.", "Acompanha a empresa MODL3."]
print(am.esquecer("modl3"))
assert am.ler_memoria() == ["Prefere valores em R$ milhões."]
assert "Prefere valores" in am.sistema_com_memoria()

historico = []
for n in range(5):
    historico.append({"role": "user", "content": f"pergunta {n}"})
    historico.append({"role": "assistant", "content": [{"type": "text", "text": f"resposta {n}"}]})
am.compactar(historico, resumir=lambda t: "RESUMO FALSO", manter=2)
assert historico[0]["role"] == "user" and "RESUMO FALSO" in historico[0]["content"]
assert historico[2]["content"] == "pergunta 3", historico[2]
print("mensagens depois de compactar:", len(historico))
am.ARQUIVO_MEMORIA.unlink()
print("ok")
