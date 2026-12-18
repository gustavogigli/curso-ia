# Gabarito da prova do bloco D

As respostas das objetivas, com explicação, estão em `bloco-d.json` (o hub usa esse arquivo na parte objetiva). Este arquivo traz a rubrica das partes 2 e 3 para o subagente corretor.

**Pontuação:** objetivas 40 (2,67 por questão), discursivas 30, práticas 30 (10 cada). Aprovação: 70 pontos. Resposta correta sem a conta vale metade do critério; diferença de arredondamento na última casa não tira ponto.

## Parte 2. Discursivas

**D1 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) Com $`\beta = 0`$, $`z = 0`$ e $`p = 0{,}5`$ para os quatro clientes; $`L = -\ln 0{,}5 = \ln 2 = 0{,}6931`$ | 1 |
| (b) Resíduos $`p - y = (0{,}5;\ 0{,}5;\ -0{,}5;\ -0{,}5)`$. Componente do intercepto: $`\tfrac14(0{,}5+0{,}5-0{,}5-0{,}5) = 0`$. Componente de $`x`$: $`\tfrac14(0 \times 0{,}5 + 1 \times 0{,}5 + 2 \times (-0{,}5) + 3 \times (-0{,}5)) = \tfrac14(-2) = -0{,}5`$. $`\nabla L = (0;\ -0{,}5)`$ | 3 (1 resíduos, 1 cada componente) |
| (c) $`\beta = (0 - 0{,}1 \times 0;\ 0 - 0{,}1 \times (-0{,}5)) = (0;\ 0{,}05)`$ | 1 |
| (d) $`z = 0{,}05\,x`$: $`p = (0{,}5000;\ 0{,}5125;\ 0{,}5250;\ 0{,}5374)`$. Perda: $`-\tfrac14[\ln 0{,}5 + \ln 0{,}4875 + \ln 0{,}5250 + \ln 0{,}5374] = 0{,}6692`$; caiu de 0,6931 | 3 (1 probabilidades, 1 perda, 1 conclusão) |
| (e) A soma dos resíduos é zero: as classes são 50/50 e todas as previsões iniciais são 0,5, então não há empurrão no intercepto | 1 |
| (f) $`e^{0{,}05} \approx 1{,}051`$: cada fatura atrasada a mais multiplica as chances de inadimplência por cerca de 1,05 (5% a mais), neste primeiro passo; com mais passos o coeficiente cresce | 1 |

**D2 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) $`QK^\top = \begin{bmatrix}1&1&0\\1&2&2\\0&2&4\end{bmatrix}`$; dividido por $`\sqrt 2`$: $`\begin{bmatrix}0{,}7071&0{,}7071&0\\0{,}7071&1{,}4142&1{,}4142\\0&1{,}4142&2{,}8284\end{bmatrix}`$ | 1 |
| (b) Linha 2 mascarada: $`(0{,}7071;\ 1{,}4142;\ -\infty)`$. $`e^{0{,}7071} = 2{,}0281`$ e $`e^{1{,}4142} = 4{,}1133`$; soma 6,1414. Pesos $`(0{,}3302;\ 0{,}6698;\ 0)`$ | 2 |
| (c) Linha 3: $`e^0 = 1`$, $`e^{1{,}4142} = 4{,}1133`$, $`e^{2{,}8284} = 16{,}919`$; soma 22,032; pesos $`(0{,}0454;\ 0{,}1867;\ 0{,}7679)`$. Saída: $`0{,}0454(1,0) + 0{,}1867(0,1) + 0{,}7679(2,2) = (1{,}5812;\ 1{,}7225)`$ | 3 (1 pesos, 2 saída) |
| (d) Sem máscara, linha 1: pontuações $`(0{,}7071;\ 0{,}7071;\ 0)`$, pesos $`(0{,}4011;\ 0{,}4011;\ 0{,}1978)`$. Problema: o token 1 enxergaria os tokens futuros; no treino, o modelo "colaria" a resposta, e na geração o futuro não existe | 2 (1 pesos, 1 explicação) |
| (e) A soma de 64 produtos independentes de variância 1 tem variância 64 e desvio padrão 8; dividir por $`\sqrt{64} = 8`$ devolve desvio 1, evita saturar o softmax (que daria gradientes quase zero). A matriz de pesos tem $`T^2`$ entradas: $`(4.096/1.024)^2 = 16`$ vezes maior | 2 (1 + 1) |

**D3 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) $`D = 20 \times 3 \times 10^9 = 6 \times 10^{10}`$ (60 bilhões de tokens). $`C = 6 \times 3 \times 10^9 \times 6 \times 10^{10} = 1{,}08 \times 10^{21}`$ FLOPs | 3 (1 D, 2 C) |
| (b) Taxa útil: $`989 \times 10^{12} \times 0{,}4 = 3{,}956 \times 10^{14}`$ FLOP/s. Tempo: $`1{,}08 \times 10^{21} / 3{,}956 \times 10^{14} = 2{,}73 \times 10^{6}`$ s $`\approx 758`$ horas-GPU. Com 64 GPUs: $`758/64 \approx 11{,}8`$ horas (cerca de 0,5 dia) | 3 (1 taxa útil, 1 horas-GPU, 1 horas e dias) |
| (c) 758 × US$ 2 ≈ US$ 1.517 | 1 |
| (d) Uso: $`2 \times 3 \times 10^9 = 6`$ GB (cabe numa GPU de 24 GB). Treino: $`16 \times 3 \times 10^9 = 48`$ GB (não cabe numa de 24 GB; exige GPU maior ou várias GPUs, com paralelismo) | 2 |
| (e) Com MFU de 20% a taxa útil cai pela metade: o tempo e o custo dobram (cerca de 1.517 horas-GPU e US$ 3.033) | 1 |

## Parte 3. Práticas

**P1 (10 pontos).** O corretor roda `python juro_real_prova.py`, abre o CSV e o PNG, e roda `ruff check` e `ruff format --check`.

| Item | Pontos |
| --- | --- |
| Leitura com `Path`, conversão de `data` e `valor`, `FileNotFoundError` tratado com mensagem clara | 2 |
| `resample("MS").last()` e junção que dá 18 meses (`dropna`) | 2 |
| Valores impressos: 18 meses; juro real médio 0,5204% ao mês; IPCA 12m do último mês 5,3512%; IPCA acumulado no período 7,968% (tolerância de 0,001 nas duas primeiras casas) | 3 (1 cada) |
| `juro_real.csv` com `;`, vírgula decimal e `utf-8-sig` (abre com acento certo no Excel) | 1 |
| `juro_real.png` honesto: título, unidade nos eixos, rótulo direto nas linhas, fonte indicada | 1 |
| Type hints nas funções e `ruff check` e `ruff format --check` sem erros | 1 |

Solução de referência (o esqueleto; rode `ruff format` para ajustar o estilo):

```python
def serie_sgs(caminho: Path, nome: str) -> pd.Series:
    try:
        pontos = json.loads(caminho.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SystemExit(f"Arquivo não encontrado: {caminho}") from None
    df = pd.DataFrame(pontos)
    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
    df["valor"] = pd.to_numeric(df["valor"])
    return df.set_index("data")["valor"].rename(nome)


def juro_real_mensal(selic_aa_pct: float, ipca_pct: float) -> float:
    selic_m = (1 + selic_aa_pct / 100) ** (1 / 12) - 1
    return ((1 + selic_m) / (1 + ipca_pct / 100) - 1) * 100


selic = serie_sgs(DADOS / "selic_432_amostra.json", "selic").resample("MS").last()
ipca = serie_sgs(DADOS / "ipca_433_amostra.json", "ipca")
tab = pd.concat([selic, ipca], axis=1).dropna()
tab["juro_real_m"] = [juro_real_mensal(s, i) for s, i in zip(tab["selic"], tab["ipca"])]
tab["ipca_12m"] = ((1 + tab["ipca"] / 100).rolling(12).apply(lambda x: x.prod()) - 1) * 100
tab.round(4).to_csv("juro_real.csv", sep=";", decimal=",", encoding="utf-8-sig")
```

Erros comuns: usar `resample("M")` ou `"ME"` em vez de `"MS"` e desalinhar as datas (a junção perde linhas); somar o IPCA em vez de compor; usar a Selic anual direto como se fosse mensal (juro real de cerca de 10% ao mês); gravar o CSV com `,` como separador e ponto decimal; gráfico com eixo y sem unidade.

**P2 (10 pontos).** O corretor roda `python credito_prova.py` e lê `p2-conclusao.md`. Os valores abaixo podem variar um pouco com a versão do scikit-learn: tolerância de 0,01 na AUC e de 5% nos custos.

| Item | Pontos |
| --- | --- |
| Base `sintetica(n=20000, seed=11)`, as duas variáveis novas e a divisão estratificada 80/20 (`random_state=42`) **antes** de ajustar qualquer coisa (inclusive o `StandardScaler`, que fica no `Pipeline`) | 2 |
| Três modelos conforme o enunciado; AUC no teste: baseline 0,500; logit cerca de 0,715; floresta cerca de 0,719 | 2 |
| IC 95% por bootstrap (500 reamostragens do teste): logit cerca de [0,697; 0,733]; floresta cerca de [0,700; 0,737]; diferença floresta menos logit cerca de +0,004, com IC cerca de [−0,002; +0,012] (contém zero) | 2 |
| Limiar $`t^* = 500/3.500 = 0{,}1429`$ e custos no teste (R$ mil): logit 2.203 com 0,5 e 1.337 com $`t^*`$; floresta 2.139 com 0,5 e 1.376 com $`t^*`$ | 2 |
| `p2-conclusao.md`: a diferença entre logit e floresta não é distinguível do ruído (o IC da diferença contém zero), então vale o modelo mais simples e interpretável; o limiar por custo reduz o custo em cerca de 35% a 40%, trocando mais falsos positivos por menos falsos negativos; ressalvas coerentes (base sintética, custos hipotéticos, probabilidades não calibradas, sem validação temporal, variáveis sensíveis) | 2 |

Com 0,5 de limiar os modelos concedem crédito a quase todos (poucos falsos positivos e cerca de 700 a 720 falsos negativos); com $`t^*`$ o número de falsos positivos sobe para cerca de 1.850 a 2.050, e os falsos negativos caem para 116 a 138. Se o aluno comparar os modelos só pelas AUC pontuais (0,715 contra 0,719) e declarar a floresta melhor, não pontue o item do bootstrap da diferença.

Solução de referência (trecho central):

```python
X_tr, X_te, y_tr, y_te = train_test_split(df, y, test_size=0.2, stratify=y, random_state=42)
modelos = {
    "baseline": DummyClassifier(strategy="prior"),
    "logit": Pipeline([("pad", StandardScaler()), ("m", LogisticRegression(max_iter=1000))]),
    "floresta": RandomForestClassifier(n_estimators=200, min_samples_leaf=20, random_state=42, n_jobs=-1),
}
rng = np.random.default_rng(0)
yy = y_te.to_numpy()
probs = {n: m.fit(X_tr, y_tr).predict_proba(X_te)[:, 1] for n, m in modelos.items()}
aucs = {n: [] for n in probs}
dif = []
for _ in range(500):
    i = rng.integers(0, len(yy), len(yy))
    for n, p in probs.items():
        aucs[n].append(roc_auc_score(yy[i], p[i]))
    dif.append(aucs["floresta"][-1] - aucs["logit"][-1])
t = 500 / (500 + 3000)
for n in ("logit", "floresta"):
    for lim in (0.5, t):
        pred = probs[n] >= lim
        fp = ((pred == 1) & (yy == 0)).sum()
        fn = ((pred == 0) & (yy == 1)).sum()
        print(n, round(lim, 4), fp * 500 + fn * 3000)
```

**P3 (10 pontos).** O corretor roda `python atencao_prova.py` e lê `p3-contas.md`.

| Item | Pontos |
| --- | --- |
| `atencao` à mão com máscara `-inf` e softmax; pesos da linha 2 (0,3302; 0,6698; 0) e saída da linha 3 (1,5812; 1,7225) batendo com a D2; sem máscara, linha 1 com (0,4011; 0,4011; 0,1978) | 3 |
| Comparação com `F.scaled_dot_product_attention(..., is_causal=True)` e diferença máxima abaixo de $`10^{-5}`$ (na referência, cerca de $`2 \times 10^{-7}`$) | 2 |
| Contagem de parâmetros do `Bloco` com $`d = 96`$: 111.840, igual a $`12 \times 96^2 + 13 \times 96`$ (110.592 + 1.248) | 2 |
| Teste de causalidade: mudar o último token mantém as posições anteriores iguais (`torch.allclose`) e muda a última | 1 |
| `p3-contas.md`: $`16.384.000 + 131.072 + 6 \times 3.152.384 + 1.024 = 35.430.400`$ parâmetros; o embedding de tokens é 46,2% do total | 2 |

Conta do bloco de $`d = 512`$: $`12 \times 512^2 = 3.145.728`$ e $`13 \times 512 = 6.656`$, total 3.152.384 por bloco; seis blocos somam 18.914.304. Embedding de tokens $`32.000 \times 512 = 16.384.000`$; de posições $`256 \times 512 = 131.072`$; LayerNorm final $`2 \times 512 = 1.024`$.

Solução de referência da função:

```python
def atencao(Q, K, V, causal=True):
    d = Q.shape[-1]
    pontos = Q @ K.transpose(-2, -1) / math.sqrt(d)
    if causal:
        T = Q.shape[-2]
        mascara = torch.tril(torch.ones(T, T, dtype=torch.bool))
        pontos = pontos.masked_fill(~mascara, float("-inf"))
    pesos = F.softmax(pontos, dim=-1)
    return pesos @ V, pesos
```

Erros comuns: esquecer o `/ sqrt(d)`; aplicar a máscara depois do softmax (os pesos deixam de somar 1); transpor o último eixo errado em tensores com 4 dimensões (`K.T` só vale para matrizes 2D); esquecer `d` do viés na contagem de parâmetros.

## O que revisar abaixo de 70%

| Se errou | Revise | Refaça |
| --- | --- | --- |
| Tipos, funções, arquivos (d01, d02, d03; P1) | 10.2, 10.6, 10.8 | `exercicios\m10\10.2`, `10.6` e `10.8` com `python testar.py` |
| NumPy e pandas (d04; P1) | 10.12, 10.13, 10.14 | Exercícios do 10.12 (eixos e broadcasting) e do 10.13 |
| Overfitting, regularização, validação (d05, d06, d07) | 11.3, 11.4, 11.5 | `exercicios\m11\11.3\vies_variancia.py` e os exercícios do 11.4 e 11.5 |
| Métricas, limiar, florestas, pipelines (d08, d09, d10; P2) | 11.7, 11.9, 11.11, 11.13 | `exercicios\m11\11.7\metricas.py` e o projeto 11.13 |
| Regressão logística e gradiente (D1) | 11.6, 12.3, 12.4 | Exercícios do 11.6 e 12.3 |
| Redes, ativações, parâmetros, PyTorch (d11, d12, d14; P3) | 12.1, 12.2, 12.5, 12.6, 12.10 | `exercicios\m12\12.1\ativacoes.py` e `12.10\bloco_transformer.py` |
| Atenção e escala (d13, d15; D2, D3; P3) | 12.9, 12.13 | `exercicios\m12\12.9\self_attention.py` e `12.13\calculo_escala.py` |

Abaixo de 70%, o corretor lista os capítulos em ordem de prioridade e diz que o aluno pode refazer a prova depois de revisar.
