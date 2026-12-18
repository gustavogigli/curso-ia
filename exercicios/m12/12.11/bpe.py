"""Tokenizador BPE (byte pair encoding) escrito do zero, no nivel de bytes."""
import re
from collections import Counter

PADRAO = re.compile(r" ?\w+| ?[^\w\s]+|\s+")      # pedacos: palavra com espaco antes, pontuacao, espacos


def contar_pares(palavras):
    pares = Counter()
    for simbolos, freq in palavras.items():
        for par in zip(simbolos, simbolos[1:]):
            pares[par] += freq
    return pares


def fundir(simbolos, par, novo):
    saida, i = [], 0
    while i < len(simbolos):
        if i < len(simbolos) - 1 and (simbolos[i], simbolos[i + 1]) == par:
            saida.append(novo)
            i += 2
        else:
            saida.append(simbolos[i])
            i += 1
    return tuple(saida)


def treinar(texto, n_fusoes, verbose=False):
    contagem = Counter(PADRAO.findall(texto))
    palavras = {tuple(bytes([b]) for b in p.encode("utf-8")): f for p, f in contagem.items()}
    fusoes = []
    for k in range(n_fusoes):
        pares = contar_pares(palavras)
        if not pares:
            break
        par, freq = pares.most_common(1)[0]
        novo = par[0] + par[1]
        fusoes.append((par, novo))
        palavras = _reaplicar(palavras, par, novo)
        if verbose:
            print(f"fusao {k+1:2d}: {par[0]!r} + {par[1]!r} -> {novo!r} (apareceu {freq}x)")
    return fusoes


def _reaplicar(palavras, par, novo):
    saida = Counter()
    for s, f in palavras.items():
        saida[fundir(s, par, novo)] += f
    return dict(saida)


def codificar(texto, fusoes):
    ordem = {par: i for i, (par, _) in enumerate(fusoes)}
    ids = []
    for pedaco in PADRAO.findall(texto):
        s = tuple(bytes([b]) for b in pedaco.encode("utf-8"))
        while len(s) > 1:
            candidatos = [(ordem[p], p) for p in zip(s, s[1:]) if p in ordem]
            if not candidatos:
                break
            _, par = min(candidatos)               # aplica primeiro a fusao mais antiga
            s = fundir(s, par, par[0] + par[1])
        ids.extend(s)
    return ids


def decodificar(simbolos):
    return b"".join(simbolos).decode("utf-8")


if __name__ == "__main__":
    print("=== Exemplo de brinquedo: low x5, lower x2, newest x6, widest x3 (fim de palavra = _) ===")
    palavras = {tuple("low_"): 5, tuple("lower_"): 2, tuple("newest_"): 6, tuple("widest_"): 3}
    for k in range(6):
        pares = contar_pares(palavras)
        par, freq = pares.most_common(1)[0]
        novo = par[0] + par[1]
        palavras = _reaplicar(palavras, par, novo)
        print(f"fusao {k+1}: {par[0]} + {par[1]} -> {novo} (apareceu {freq}x)")
        for s_, f_ in palavras.items():
            print("     ", " ".join(s_), f"  x{f_}")

    print("\n=== BPE nos romances de Machado ===")
    from machado_dados import carregar
    texto = carregar()[:400_000]
    for n in (0, 100, 500):
        f = treinar(texto, n)
        ids = codificar(texto, f)
        print(f"{n:4d} fusoes | vocabulario {256 + n:4d} | {len(ids):7,} tokens | "
              f"{len(texto.encode('utf-8'))/len(ids):.2f} bytes por token")
        if n == 500:
            frase = "Capitu era a minha companheira de infância."
            toks = codificar(frase, f)
            print("frase:", frase)
            print("tokens:", [t.decode("utf-8", errors="replace") for t in toks])
            print(f"{len(frase.encode('utf-8'))} bytes -> {len(toks)} tokens | ida e volta ok: {decodificar(toks) == frase}")
