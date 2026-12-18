"""9.6: troca dados pessoais por marcadores ANTES de enviar texto a uma API, e restaura depois.

Detecta CPF e CNPJ (com conferência dos dígitos verificadores), e-mail e telefone brasileiro.
É uma primeira camada: NÃO pega nomes nem endereços. Nada aqui chama API.
Teste: python anonimizar.py
"""
import re

RE_CPF = re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b")
RE_CNPJ = re.compile(r"\b\d{2}\.?\d{3}\.?\d{3}/?\d{4}-?\d{2}\b")
RE_EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")
RE_TEL = re.compile(r"(?:\+55\s?)?\(?\b\d{2}\)?\s?9?\d{4}-?\d{4}\b")


def so_digitos(texto):
    return re.sub(r"\D", "", texto)


def cpf_valido(texto):
    d = [int(c) for c in so_digitos(texto)]
    if len(d) != 11 or len(set(d)) == 1:
        return False
    for i in (9, 10):
        soma = sum(d[j] * (i + 1 - j) for j in range(i))
        if (soma * 10 % 11) % 10 != d[i]:
            return False
    return True


def cnpj_valido(texto):
    d = [int(c) for c in so_digitos(texto)]
    if len(d) != 14 or len(set(d)) == 1:
        return False
    pesos = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    for i in (12, 13):
        soma = sum(d[j] * pesos[j + 13 - i] for j in range(i))
        resto = soma % 11
        if (0 if resto < 2 else 11 - resto) != d[i]:
            return False
    return True


def anonimizar(texto):
    """Devolve (texto_anonimo, mapa). O mapa liga cada marcador ao valor original."""
    mapa = {}
    contagem = {}

    def marcador(tipo, valor):
        for m, v in mapa.items():
            if v == valor:
                return m
        contagem[tipo] = contagem.get(tipo, 0) + 1
        nome = f"<{tipo}_{contagem[tipo]}>"
        mapa[nome] = valor
        return nome

    # CNPJ antes de CPF, porque um CNPJ contém sequências que parecem CPF.
    texto = RE_CNPJ.sub(lambda m: marcador("CNPJ", m.group()) if cnpj_valido(m.group()) else m.group(), texto)
    texto = RE_CPF.sub(lambda m: marcador("CPF", m.group()) if cpf_valido(m.group()) else m.group(), texto)
    texto = RE_EMAIL.sub(lambda m: marcador("EMAIL", m.group()), texto)
    texto = RE_TEL.sub(lambda m: marcador("TEL", m.group()), texto)
    return texto, mapa


def restaurar(texto, mapa):
    for nome, valor in mapa.items():
        texto = texto.replace(nome, valor)
    return texto


if __name__ == "__main__":
    original = (
        "Cliente Maria S. (CPF 529.982.247-25, e-mail maria@exemplo.com.br, tel (11) 91234-5678) "
        "pediu revisão do contrato da empresa 11.222.333/0001-81. Número solto 123.456.789-00 não é CPF."
    )
    anonimo, mapa = anonimizar(original)
    print(anonimo)
    print(mapa)
    assert "529.982.247-25" not in anonimo and "11.222.333/0001-81" not in anonimo
    assert "123.456.789-00" in anonimo  # dígitos verificadores errados: não é CPF
    assert restaurar(anonimo, mapa) == original
    assert cpf_valido("52998224725") and not cpf_valido("11111111111")
    assert cnpj_valido("11222333000181") and not cnpj_valido("11222333000182")
    print("tudo certo")
