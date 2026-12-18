# Soluções do módulo 10

Soluções comentadas. Tente primeiro; abra aqui para conferir. Os exercícios com arquivos iniciais trazem `exercicios.py` (para completar) e `testar.py` (para conferir com `python testar.py`).

## 10.1 Rodando Python

**Básico.** No REPL: `5000 * 1.01 ** 6` dá `5307.602...` (R$ 5.307,60). Saia com `exit()`.

**Intermediário.** `((1 + 14.25/100) / (1 + 5.53/100) - 1) * 100` dá 8,26 (juro real de 8,26% ao ano). O `py -0p` mostra uma lista; o Python com asterisco (`*`) é o que `py` usa sem argumentos.

**Desafio.** Célula 1: `selic = 15.0` e `ipca = 5.35`. Célula 2: `juro_real = ((1 + selic/100) / (1 + ipca/100) - 1) * 100`. Célula 3: `print(round(juro_real, 2))`. Depois de reiniciar o kernel, rodar só a célula 2 dá `NameError: name 'selic' is not defined`: o kernel perdeu as variáveis, e elas só existem depois de rodar a célula 1. Moral: um notebook confiável roda do começo ao fim (**Run All**).

## 10.2 Variáveis e tipos

No básico, `**` é a potência e `round(..., 2)` fecha em centavos. No intermediário, `replace` tira o `%` e troca a vírgula antes do `float`. No desafio, `Decimal(v)` recebe **texto**, e `sum(..., Decimal("0"))` começa a soma num `Decimal`. Para comparar: somando `0.1` dez vezes com um laço em `float`, o total é `0.9999999999999999`; com `Decimal("0.1")`, é exatamente `1.0`.

```python
from decimal import Decimal


def valor_futuro(principal, taxa, periodos):
    """Básico: principal * (1 + taxa) ** periodos. Ex.: valor_futuro(1000, 0.01, 12) -> 1126.83 (arredondado)."""
    return round(principal * (1 + taxa) ** periodos, 2)


def taxa_real(nominal_pct, inflacao_pct):
    """Intermediário: juro real de Fisher, em %, arredondado a 2 casas. taxa_real(15, 5.35) -> 9.16."""
    return round(((1 + nominal_pct / 100) / (1 + inflacao_pct / 100) - 1) * 100, 2)


def percentual_para_float(texto):
    """Intermediário: '13,75%' -> 13.75 (troque a vírgula por ponto e tire o %)."""
    return float(texto.replace("%", "").replace(",", ".").strip())


def soma_exata(valores):
    """Desafio: recebe textos como '0.10' e devolve a soma como Decimal (sem erro de float)."""
    return sum((Decimal(v) for v in valores), Decimal("0"))
```

Saída esperada de `python testar.py` com a solução:

```text
[ok]    teste_valor_futuro
[ok]    teste_taxa_real
[ok]    teste_percentual_para_float
[ok]    teste_soma_exata
4 de 4 testes passaram
```

## 10.3 Strings e f-strings

`formatar_brl` usa o marcador temporário `X` para não desfazer a primeira troca. `data_iso` encadeia `strptime` e `strftime`. `primeiro_numero` percorre as palavras, limpa pontuação das pontas e tenta `float`; o `except ValueError: continue` pula o que não é número. `tabela` usa `:<6` e `:>8.2f` dentro do f-string.

```python
from datetime import datetime


def formatar_brl(valor):
    """Básico: 1234567.891 -> 'R$ 1.234.567,89'."""
    texto = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return "R$ " + texto


def data_iso(texto_bcb):
    """Intermediário: '19/06/2025' (formato do Banco Central) -> '2025-06-19'."""
    return datetime.strptime(texto_bcb, "%d/%m/%Y").strftime("%Y-%m-%d")


def primeiro_numero(texto):
    """Intermediário: devolve o primeiro número do texto como float, aceitando vírgula decimal.
    'elevar a Selic em 0,25 ponto percentual' -> 0.25. Se não houver número, devolve None."""
    for palavra in texto.split():
        limpa = palavra.strip(".,;:()%").replace(",", ".")
        try:
            return float(limpa)
        except ValueError:
            continue
    return None


def tabela(linhas):
    """Desafio: recebe [(ticker, preco), ...] e devolve um texto com uma linha por item,
    ticker alinhado à esquerda em 6 colunas e preço alinhado à direita em 8, com 2 casas:
    'PETR4    38.42'."""
    return "\n".join(f"{t:<6}{p:>8.2f}" for t, p in linhas)
```

Saída esperada de `python testar.py` com a solução:

```text
[ok]    teste_formatar_brl
[ok]    teste_data_iso
[ok]    teste_primeiro_numero
[ok]    teste_tabela
4 de 4 testes passaram
```

## 10.4 Listas, dicionários, tuplas e conjuntos

`acumulado` compõe os fatores `1 + v/100`. `agrupar_por_ano` usa `setdefault` para criar a lista do ano na primeira vez; o ano é o terceiro pedaço de `dd/mm/aaaa`. `mais_frequentes` conta com `dict.get(chave, 0) + 1` e ordena por `(-contagem, palavra)`: o sinal negativo faz o maior vir primeiro e a palavra desempata em ordem alfabética.

```python
def acumulado(variacoes_pct):
    """Básico: [1.0, 2.0] -> 3.02 (composição: (1,01 * 1,02 - 1) * 100), arredondado a 2 casas."""
    fator = 1.0
    for v in variacoes_pct:
        fator *= 1 + v / 100
    return round((fator - 1) * 100, 2)


def agrupar_por_ano(pontos):
    """Intermediário: recebe [{'data': '01/02/2025', 'valor': '1.31'}, ...] (formato SGS)
    e devolve {2025: [1.31, ...], ...} com os valores como float."""
    grupos = {}
    for p in pontos:
        ano = int(p["data"].split("/")[2])
        grupos.setdefault(ano, []).append(float(p["valor"]))
    return grupos


def mais_frequentes(texto, n):
    """Desafio: as n palavras mais frequentes (minúsculas, sem pontuação), como lista de tuplas
    (palavra, contagem). Empate: ordem alfabética."""
    contagem = {}
    for palavra in texto.lower().split():
        palavra = palavra.strip(".,;:!?()")
        if palavra:
            contagem[palavra] = contagem.get(palavra, 0) + 1
    ordenado = sorted(contagem.items(), key=lambda par: (-par[1], par[0]))
    return ordenado[:n]
```

Saída esperada de `python testar.py` com a solução:

```text
[ok]    teste_acumulado
[ok]    teste_agrupar_por_ano
[ok]    teste_mais_frequentes
3 de 3 testes passaram
```

## 10.5 Controle de fluxo

`meses_para_dobrar` é um `while` com contador: a condição `saldo < 2` muda a cada volta. `primeiro_acima` devolve no primeiro acerto, e o `None` final cobre o caso de nunca acontecer. `saldos_com_aporte` aplica `(saldo + aporte) * (1 + taxa)` e guarda cada saldo arredondado.

```python
def leitura_juro_real(juro_real):
    """Básico: > 8 -> 'muito restritivo'; > 4 -> 'restritivo'; senão 'neutro ou expansionista'."""
    if juro_real > 8:
        return "muito restritivo"
    elif juro_real > 4:
        return "restritivo"
    return "neutro ou expansionista"


def meses_para_dobrar(taxa_mensal):
    """Intermediário: com while, conte quantos meses um valor leva para dobrar. 0.01 -> 70."""
    saldo, meses = 1.0, 0
    while saldo < 2:
        saldo *= 1 + taxa_mensal
        meses += 1
    return meses


def primeiro_acima(valores, limite):
    """Intermediário: índice do primeiro valor maior que limite, ou None."""
    for i, v in enumerate(valores):
        if v > limite:
            return i
    return None


def saldos_com_aporte(aporte, taxa_mensal, meses):
    """Desafio: lista com o saldo no fim de cada mês, aportando no começo de cada mês:
    saldo = (saldo + aporte) * (1 + taxa). saldos_com_aporte(100, 0.01, 2) -> [101.0, 203.01]."""
    saldo, historico = 0.0, []
    for _ in range(meses):
        saldo = (saldo + aporte) * (1 + taxa_mensal)
        historico.append(round(saldo, 2))
    return historico
```

Saída esperada de `python testar.py` com a solução:

```text
[ok]    teste_leitura
[ok]    teste_meses_para_dobrar
[ok]    teste_primeiro_acima
[ok]    teste_saldos_com_aporte
4 de 4 testes passaram
```

## 10.6 Funções

`vpl` usa uma expressão geradora com `enumerate`. `media_movel` fatia a lista (`valores[i : i + janela]`) em cada posição em que cabe uma janela inteira. `aplicar` repassa `**opcoes`. `tir` usa a bisseção: `vpl` troca de sinal entre `baixo` e `alto`, e a cada volta a metade com o zero é mantida; 200 voltas sobram para precisão de `float`.

```python
def vpl(taxa, fluxos):
    """Básico: valor presente líquido; fluxos[0] é hoje. vpl(0.10, [-1000, 1100]) -> 0.0."""
    return sum(f / (1 + taxa) ** t for t, f in enumerate(fluxos))


def media_movel(valores, janela=3):
    """Intermediário: média móvel simples. Devolve só as janelas completas.
    media_movel([1, 2, 3, 4], 2) -> [1.5, 2.5, 3.5]."""
    return [sum(valores[i : i + janela]) / janela for i in range(len(valores) - janela + 1)]


def aplicar(funcao, valores, **opcoes):
    """Intermediário: chama funcao(v, **opcoes) para cada v e devolve a lista de resultados."""
    return [funcao(v, **opcoes) for v in valores]


def tir(fluxos, baixo=-0.99, alto=10.0):
    """Desafio: taxa interna de retorno pelo método da bisseção (use a sua função vpl).
    Devolve a taxa com erro menor que 1e-6. tir([-1000, 1100]) -> 0.10."""
    for _ in range(200):
        meio = (baixo + alto) / 2
        if vpl(baixo, fluxos) * vpl(meio, fluxos) <= 0:
            alto = meio
        else:
            baixo = meio
    return (baixo + alto) / 2
```

Saída esperada de `python testar.py` com a solução:

```text
[ok]    teste_vpl
[ok]    teste_media_movel
[ok]    teste_aplicar
[ok]    teste_tir
4 de 4 testes passaram
```

## 10.7 Erros e exceções

`converter_float_br` traduz o erro do `float` numa mensagem melhor, com `from None`. `ler_serie_segura` captura `KeyError` (chave ausente) e `ValueError`/`TypeError` (valor ruim) por ponto, para que um ponto defeituoso não derrube a lista. `com_retentativas` captura **só** `ConnectionError`; na última tentativa, `raise` sem argumento repete a exceção atual.

```python
import time


def converter_float_br(texto):
    """Básico: '13,75' -> 13.75. Se não for número, levante ValueError com a mensagem
    "valor inválido: 'abc'" (repr do texto)."""
    try:
        return float(texto.replace(",", "."))
    except ValueError:
        raise ValueError(f"valor inválido: {texto!r}") from None


def ler_serie_segura(pontos):
    """Intermediário: recebe pontos do SGS e devolve (validos, erros). Cada ponto bom vira
    (data, float); cada ponto ruim (sem chave, ou valor não numérico) vira uma string com o motivo.
    Nunca levanta exceção."""
    validos, erros = [], []
    for i, p in enumerate(pontos):
        try:
            validos.append((p["data"], float(p["valor"])))
        except KeyError as erro:
            erros.append(f"ponto {i}: falta a chave {erro}")
        except (ValueError, TypeError):
            erros.append(f"ponto {i}: valor inválido {p.get('valor')!r}")
    return validos, erros


def com_retentativas(funcao, tentativas=3, espera=0.0):
    """Desafio: chama funcao(); se levantar ConnectionError, espera `espera` segundos (dobrando a
    cada falha) e tenta de novo, até `tentativas`. Na última falha, deixe o erro subir.
    Outros tipos de erro NÃO devem ser repetidos."""
    for tentativa in range(1, tentativas + 1):
        try:
            return funcao()
        except ConnectionError:
            if tentativa == tentativas:
                raise
            time.sleep(espera * 2 ** (tentativa - 1))
```

Saída esperada de `python testar.py` com a solução:

```text
[ok]    teste_converter
[ok]    teste_ler_serie_segura
[ok]    teste_retentativas_sucesso
[ok]    teste_retentativas_esgota
[ok]    teste_nao_repete_outros_erros
5 de 5 testes passaram
```

## 10.8 Arquivos, JSON e CSV

`ler_pontos` usa `Path.read_text(encoding="utf-8")` e `json.loads`. `salvar_csv_br` combina `newline=""`, `utf-8-sig` e `delimiter=";"`. `registrar_custo` abre em modo `"a"` e grava uma linha por chamada; `somar_custos` lê as linhas e soma, tratando a ausência do arquivo.

```python
import csv
import json
from pathlib import Path


def ler_pontos(caminho):
    """Básico: lê um JSON do SGS (utf-8) e devolve lista de (data_texto, valor_float)."""
    bruto = json.loads(Path(caminho).read_text(encoding="utf-8"))
    return [(p["data"], float(p["valor"])) for p in bruto]


def salvar_csv_br(pontos, caminho):
    """Intermediário: grava CSV para o Excel brasileiro: separador ';', vírgula decimal,
    codificação utf-8-sig, cabeçalho 'data;valor'."""
    with open(caminho, "w", newline="", encoding="utf-8-sig") as f:
        escritor = csv.writer(f, delimiter=";")
        escritor.writerow(["data", "valor"])
        for data, valor in pontos:
            escritor.writerow([data, str(valor).replace(".", ",")])


def registrar_custo(caminho, modelo, tokens_entrada, tokens_saida):
    """Desafio: acrescenta UMA linha JSON ao arquivo .jsonl com
    {"modelo", "custo_usd"}; o custo usa Haiku 5.5 (US$ 0,10 e US$ 0,50 por milhão), 6 casas."""
    custo = round((tokens_entrada * 0.10 + tokens_saida * 0.50) / 1_000_000, 6)
    with open(caminho, "a", encoding="utf-8") as f:
        f.write(json.dumps({"modelo": modelo, "custo_usd": custo}, ensure_ascii=False) + "\n")


def somar_custos(caminho):
    """Desafio: soma o custo_usd de todas as linhas do .jsonl (0.0 se o arquivo não existir)."""
    caminho = Path(caminho)
    if not caminho.exists():
        return 0.0
    linhas = caminho.read_text(encoding="utf-8").splitlines()
    return round(sum(json.loads(l)["custo_usd"] for l in linhas if l.strip()), 6)
```

Saída esperada de `python testar.py` com a solução:

```text
[ok]    teste_ler_pontos
[ok]    teste_salvar_csv_br
[ok]    teste_custos
3 de 3 testes passaram
```


## 10.9 Módulos, pip, ambientes virtuais e uv

**Básico.** `meus_calculos.py`:

```python
def retorno(preco_inicial, preco_final):
    return preco_final / preco_inicial - 1


print("meus_calculos carregado")

if __name__ == "__main__":
    print(retorno(100, 110))  # 0.10000000000000009
```

Em outro arquivo, `import meus_calculos` imprime só `meus_calculos carregado`; o bloco de teste não roda, porque `__name__` vale `"meus_calculos"` e não `"__main__"`.

**Intermediário.**

```powershell
pip freeze > requirements-teste.txt
py -3.14 -m venv ~\cursos\venv-teste
~\cursos\venv-teste\Scripts\Activate.ps1
pip install -r requirements-teste.txt
pip freeze
```

O `pip freeze` dos dois ambientes deve ser igual: o `requirements.txt` recriou o primeiro. Para voltar ao `venv-m10`, rode `deactivate` e ative o outro.

**Desafio.**

```powershell
cd ~\cursos
uv init selic-cli --python 3.14
cd selic-cli
uv add pandas
uv add --dev ruff
uv run main.py
Remove-Item -Recurse -Force .venv
uv sync
uv run main.py
```

O `uv.lock` guarda as versões exatas de todas as dependências (inclusive as indiretas, como `numpy` e `python-dateutil`). Por isso o `uv sync` recria um `.venv` idêntico mesmo meses depois, e o `uv run main.py` imprime a mesma mensagem. Os dois arquivos (`pyproject.toml` e `uv.lock`) vão para o Git; o `.venv` não.

## 10.10 Classes e objetos

`Posicao` é uma `dataclass` com uma `property`. `Carteira.adicionar` recalcula o preço médio ponderado: `(custo antigo + qtd * preco) / nova quantidade`. `Conta.sacar` valida **antes** de alterar o saldo, para que um saque recusado não deixe rastro.

```python
from dataclasses import dataclass


@dataclass
class Posicao:
    """Básico: dataclass com ticker (str), quantidade (int) e preco_medio (float).
    Adicione a propriedade `valor_de_custo` = quantidade * preco_medio."""
    ticker: str
    quantidade: int
    preco_medio: float

    @property
    def valor_de_custo(self):
        return self.quantidade * self.preco_medio


class Carteira:
    """Intermediário: guarda posições por ticker.
    - adicionar(ticker, quantidade, preco): cria a posição ou, se já existe, soma a quantidade
      e recalcula o preço médio ponderado.
    - valor_de_custo(): soma dos valores de custo.
    - tickers(): lista ordenada dos tickers."""

    def __init__(self):
        self.posicoes = {}

    def adicionar(self, ticker, quantidade, preco):
        if ticker in self.posicoes:
            p = self.posicoes[ticker]
            total = p.valor_de_custo + quantidade * preco
            p.quantidade += quantidade
            p.preco_medio = total / p.quantidade
        else:
            self.posicoes[ticker] = Posicao(ticker, quantidade, preco)

    def valor_de_custo(self):
        return sum(p.valor_de_custo for p in self.posicoes.values())

    def tickers(self):
        return sorted(self.posicoes)


class SaldoInsuficiente(Exception):
    """Exceção própria, usada pela Conta."""


class Conta:
    """Desafio: conta com saldo. depositar(valor) soma; sacar(valor) subtrai ou levanta
    SaldoInsuficiente (e não altera o saldo). Valores <= 0 levantam ValueError.
    O atributo `extrato` guarda tuplas ('deposito'|'saque', valor)."""

    def __init__(self, saldo=0.0):
        self.saldo = saldo
        self.extrato = []

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("valor deve ser positivo")
        self.saldo += valor
        self.extrato.append(("deposito", valor))

    def sacar(self, valor):
        if valor <= 0:
            raise ValueError("valor deve ser positivo")
        if valor > self.saldo:
            raise SaldoInsuficiente(f"saldo {self.saldo}, saque {valor}")
        self.saldo -= valor
        self.extrato.append(("saque", valor))
```

Saída esperada de `python testar.py` com a solução:

```text
[ok]    teste_posicao
[ok]    teste_carteira
[ok]    teste_conta
[ok]    teste_conta_erros
4 de 4 testes passaram
```

## 10.11 Type hints e ruff

O verificador usa `typing.get_type_hints` para ler as anotações. A `Ordem` é uma `dataclass` com `Literal["compra", "venda"]`. Depois de anotar, rode `ruff check exercicios.py` e `ruff format exercicios.py`.

```python
from dataclasses import dataclass
from typing import Literal


def retorno(preco_inicial: float, preco_final: float) -> float:
    return preco_final / preco_inicial - 1


def maior_alta(retornos: list[float]) -> float | None:
    return max(retornos) if retornos else None


@dataclass
class Ordem:
    ticker: str
    quantidade: int
    lado: Literal["compra", "venda"]


def resumo_ordens(ordens: list[Ordem]) -> dict[str, int]:
    saldo: dict[str, int] = {}
    for o in ordens:
        sinal = 1 if o.lado == "compra" else -1
        saldo[o.ticker] = saldo.get(o.ticker, 0) + sinal * o.quantidade
    return saldo
```

Saída esperada de `python testar.py` com a solução:

```text
[ok]    teste_retorno
[ok]    teste_maior_alta
[ok]    teste_ordem_e_resumo
3 de 3 testes passaram
```

## 10.12 NumPy essencial

`retornos_simples` é `p[1:] / p[:-1] - 1`. `beta_mqo` resolve as equações normais com `np.linalg.solve`. `r_quadrado` é `1 - SQR/SQT`. `mqo_completo` acrescenta `sigma2 = SQR/(n-k)`, a matriz de variâncias `sigma2 * inv(X'X)` e os erros-padrão pela raiz da diagonal; a estatística t é `beta / ep`.

```python
import numpy as np


def retornos_simples(precos):
    """Básico: array de preços -> array de retornos simples (um elemento a menos). Sem laço."""
    precos = np.asarray(precos, dtype=float)
    return precos[1:] / precos[:-1] - 1


def beta_mqo(X, y):
    """Intermediário: coeficientes de MQO resolvendo (X'X) b = X'y com np.linalg.solve.
    X já inclui a coluna de 1s."""
    return np.linalg.solve(X.T @ X, X.T @ y)


def r_quadrado(y, y_previsto):
    """Intermediário: R2 = 1 - SQR/SQT."""
    sqr = np.sum((y - y_previsto) ** 2)
    sqt = np.sum((y - y.mean()) ** 2)
    return float(1 - sqr / sqt)


def mqo_completo(X, y):
    """Desafio: devolve (beta, erros_padrao, estatisticas_t) com variância clássica
    sigma2 * (X'X)^-1, sigma2 = SQR / (n - k)."""
    n, k = X.shape
    beta = np.linalg.solve(X.T @ X, X.T @ y)
    resid = y - X @ beta
    sigma2 = resid @ resid / (n - k)
    ep = np.sqrt(np.diag(sigma2 * np.linalg.inv(X.T @ X)))
    return beta, ep, beta / ep
```

Saída esperada de `python testar.py` com a solução:

```text
[ok]    teste_retornos
[ok]    teste_beta_mqo
[ok]    teste_r2
[ok]    teste_mqo_completo
4 de 4 testes passaram
```

## 10.13 pandas com dados do BCB e do IBGE

`carregar_sgs` converte data e valor do SGS. `media_por_ano` agrupa pelo ano do índice. `acumulado_12m` é o `rolling(12)` com `np.prod`. No desafio, `resample('MS').last()` leva a Selic diária ao fim de cada mês, `concat` alinha com o IPCA e o juro real ex-post é comparado ao limite; na amostra, 5 meses passam de 8%.

```python
import json
from pathlib import Path

import numpy as np
import pandas as pd


def carregar_sgs(caminho):
    """Básico: JSON do SGS -> Series float com índice datetime (datas dd/mm/aaaa)."""
    pontos = json.loads(Path(caminho).read_text(encoding="utf-8"))
    df = pd.DataFrame(pontos)
    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
    df["valor"] = pd.to_numeric(df["valor"])
    return df.set_index("data")["valor"]


def media_por_ano(serie):
    """Intermediário: média da série por ano -> Series com índice de anos (int)."""
    return serie.groupby(serie.index.year).mean()


def acumulado_12m(variacao_mensal_pct):
    """Intermediário: IPCA acumulado em 12 meses, em %, com rolling. Os 11 primeiros valores são NaN."""
    fator = 1 + variacao_mensal_pct / 100
    return (fator.rolling(12).apply(np.prod, raw=True) - 1) * 100


def meses_de_juro_real_alto(selic_diaria, ipca_mensal, limite=8.0):
    """Desafio: devolve o número de meses em que o juro real ex-post (Selic do fim do mês contra
    IPCA 12m) ficou acima do limite (em %). Use resample('MS').last(), concat, acumulado_12m."""
    selic_m = selic_diaria.resample("MS").last()
    df = pd.concat([selic_m.rename("selic"), ipca_mensal.rename("ipca")], axis=1)
    df["ipca_12m"] = acumulado_12m(df["ipca"])
    real = ((1 + df["selic"] / 100) / (1 + df["ipca_12m"] / 100) - 1) * 100
    return int((real > limite).sum())
```

Saída esperada de `python testar.py` com a solução:

```text
[ok]    teste_carregar
[ok]    teste_media_por_ano
[ok]    teste_acumulado_12m
[ok]    teste_juro_real_alto
4 de 4 testes passaram
```

## 10.14 Gráficos com matplotlib

Todas as funções seguem o padrão `fig, ax = plt.subplots(...)`, desenham, e terminam em `fig.savefig`. Em `grafico_barras`, a cor sai de uma compreensão de lista. Em `painel`, `squeeze=False` garante que `eixos` seja sempre uma matriz 2D, mesmo com 1 série.

```python
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def grafico_linha(datas, valores, titulo, caminho):
    """Básico: gráfico de linha com título e rótulo no eixo y, salvo em `caminho` (PNG).
    Devolve a Figure."""
    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.plot(datas, valores, color="#257de0", linewidth=2)
    ax.set_title(titulo, loc="left")
    ax.set_ylabel("% ao ano")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(Path(caminho), dpi=100)
    return fig


def grafico_barras(rotulos, valores, caminho):
    """Intermediário: barras verticais; valores negativos em laranja (#f47230), positivos em azul
    (#257de0). Salva em `caminho` e devolve a Figure."""
    fig, ax = plt.subplots(figsize=(7, 3.5))
    cores = ["#f47230" if v < 0 else "#257de0" for v in valores]
    ax.bar(rotulos, valores, color=cores)
    ax.axhline(0, color="#666666", linewidth=1)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(Path(caminho), dpi=100)
    return fig


def painel(series, caminho):
    """Desafio: `series` é {nome: (datas, valores)}. Um subgráfico por série, empilhados,
    com eixo x compartilhado e o nome da série como título de cada um. Salva e devolve a Figure."""
    n = len(series)
    fig, eixos = plt.subplots(n, 1, figsize=(7, 2.5 * n), sharex=True, squeeze=False)
    for ax, (nome, (datas, valores)) in zip(eixos[:, 0], series.items()):
        ax.plot(datas, valores, linewidth=2)
        ax.set_title(nome, loc="left")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(Path(caminho), dpi=100)
    return fig
```

Saída esperada de `python testar.py` com a solução:

```text
[ok]    teste_linha
[ok]    teste_barras
[ok]    teste_painel
3 de 3 testes passaram
```

## 10.15 async básico

`somar_depois` é `await asyncio.sleep` seguido de `return`. `rodar_todas` é um `gather` com `return_exceptions=True`. `rodar_limitado` embrulha cada fábrica numa corrotina que passa por um `Semaphore`; como as fábricas só criam a corrotina quando chamadas dentro do `async with`, o limite funciona.

```python
import asyncio


async def somar_depois(a, b, espera):
    """Básico: espera `espera` segundos (asyncio.sleep) e devolve a + b."""
    await asyncio.sleep(espera)
    return a + b


async def rodar_todas(corrotinas):
    """Intermediário: roda a lista de corrotinas ao mesmo tempo e devolve os resultados
    na mesma ordem. Se uma falhar, devolva o objeto da exceção naquele lugar (sem derrubar as outras)."""
    return await asyncio.gather(*corrotinas, return_exceptions=True)


async def rodar_limitado(fabricas, simultaneas):
    """Desafio: `fabricas` é uma lista de funções SEM argumentos que criam uma corrotina quando
    chamadas. Rode todas, mas com no máximo `simultaneas` ao mesmo tempo (Semaphore).
    Devolva os resultados na ordem."""
    limite = asyncio.Semaphore(simultaneas)

    async def uma(fabrica):
        async with limite:
            return await fabrica()

    return await asyncio.gather(*(uma(f) for f in fabricas))
```

Saída esperada de `python testar.py` com a solução:

```text
[ok]    teste_somar_depois
[ok]    teste_rodar_todas
[ok]    teste_rodar_limitado
3 de 3 testes passaram
```
