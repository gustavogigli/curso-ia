# Capítulo 8.4: três jeitos de cortar um texto em chunks
# Rode com: python chunking.py
import re

TEXTO = """1. A atividade econômica mostrou crescimento moderado no trimestre.
O consumo das famílias desacelerou, enquanto os investimentos avançaram.

2. A inflação segue acima da meta. As expectativas de mercado para 12 meses
permanecem desancoradas, o que exige cautela do Comitê.

3. O Comitê decidiu, por unanimidade, manter a taxa Selic em 15,00% a.a.
A decisão considera o cenário de incerteza e a necessidade de convergência."""


def corte_fixo(texto, tamanho, sobreposicao):
    # janela de `tamanho` caracteres que anda `tamanho - sobreposicao` por vez
    passo = tamanho - sobreposicao
    chunks = []
    for inicio in range(0, len(texto), passo):
        chunk = texto[inicio : inicio + tamanho]
        if chunk.strip():
            chunks.append(chunk.strip())
        if inicio + tamanho >= len(texto):
            break
    return chunks


def corte_por_paragrafo(texto, maximo):
    # junta parágrafos inteiros até estourar `maximo` caracteres
    paragrafos = [p.strip() for p in re.split(r"\n\s*\n", texto) if p.strip()]
    chunks = []
    atual = ""
    for p in paragrafos:
        if atual and len(atual) + len(p) + 2 > maximo:
            chunks.append(atual)
            atual = p
        else:
            atual = (atual + "\n\n" + p) if atual else p
    if atual:
        chunks.append(atual)
    return chunks


def corte_por_sentenca(texto, maximo):
    # quebra em sentenças (ponto final, ? ou !) e junta até `maximo`
    sentencas = re.split(r"(?<=[.!?])\s+", texto.replace("\n", " "))
    chunks = []
    atual = ""
    for s in sentencas:
        if atual and len(atual) + len(s) + 1 > maximo:
            chunks.append(atual)
            atual = s
        else:
            atual = (atual + " " + s) if atual else s
    if atual:
        chunks.append(atual)
    return chunks


if __name__ == "__main__":
    print("TEXTO:", len(TEXTO), "caracteres\n")
    fixo = corte_fixo(TEXTO, 150, 30)
    print(f"--- corte fixo (150, sobreposição 30): {len(fixo)} chunks")
    for i, c in enumerate(fixo):
        print(f"[{i}] {len(c)} car.: {c!r}")
    par = corte_por_paragrafo(TEXTO, 260)
    print(f"\n--- por parágrafo (máx. 260): {len(par)} chunks")
    for i, c in enumerate(par):
        print(f"[{i}] {len(c)} car.: {c[:60]!r}...")
    sen = corte_por_sentenca(TEXTO, 200)
    print(f"\n--- por sentença (máx. 200): {len(sen)} chunks")
    for i, c in enumerate(sen):
        print(f"[{i}] {len(c)} car.: {c[:60]!r}...")
