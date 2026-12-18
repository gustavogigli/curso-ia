# Prova do bloco D: Fundamentos técnicos

Módulos 10 (Python), 11 (Machine learning clássico) e 12 (Deep learning e transformers).

| Parte | Formato | Pontos | Tempo sugerido |
| --- | --- | --- | --- |
| 1. Objetivas | 15 questões no modo prova do site | 40 | 30 min |
| 2. Discursivas | 3 questões, respostas num arquivo | 30 | 30 min |
| 3. Práticas | 3 tarefas no seu computador | 30 | 60 min |
| Total | | 100 | 120 min |

**Aprovação: 70 pontos.** Sem consulta à apostila durante a prova. Pode usar calculadora, o `help()` e a documentação embutida das bibliotecas (`help(np.mean)`, `?` no Python), como usaria no trabalho. Mostre as contas: resposta sem conta vale metade.

Nenhuma tarefa desta prova usa API paga: **o custo de API é zero**. O tempo de máquina é só o do seu computador.

O gabarito fica em `provas/gabaritos/`. Código de honra: abra só depois de entregar.

## Como entregar

1. Crie a pasta `C:\Users\<você>\cursos\provas\bloco-d`.
2. Faça a parte 1 no site: menu **Modo prova** → **Prova do bloco D**. Anote a nota e as questões que errou num arquivo `objetivas.txt` dentro da pasta.
3. Escreva as respostas da parte 2 em `discursivas.md`, na mesma pasta, com as contas.
4. Faça a parte 3 seguindo as instruções de cada tarefa (subpastas `p1`, `p2` e `p3`). Antes de entregar, apague arquivos grandes que os programas criarem (`dados\`, `*.pt`).
5. No Claude Code, dentro da pasta do curso, peça: `use o subagente corretor para corrigir a minha prova do bloco D, que está em C:\Users\<você>\cursos\provas\bloco-d`.

## Parte 1. Objetivas (40 pontos)

As 15 questões estão no modo prova do site, com cronômetro de 30 minutos. Cada questão vale 40 ÷ 15 ≈ 2,67 pontos.

## Parte 2. Discursivas (30 pontos, 10 cada)

Responda com as contas e uma conclusão de 2 a 4 linhas em cada questão.

**D1. (Um passo de gradiente na regressão logística, capítulos 11.6, 12.3 e 12.4)** Quatro clientes de cartão. A variável $`x`$ é o número de faturas atrasadas nos últimos 3 meses e $`y = 1`$ indica inadimplência:

| Cliente | $`x`$ | $`y`$ |
| --- | --- | --- |
| 1 | 0 | 0 |
| 2 | 1 | 0 |
| 3 | 2 | 1 |
| 4 | 3 | 1 |

O modelo é $`p = \sigma(\beta_0 + \beta_1 x)`$ com $`\sigma(z) = 1/(1+e^{-z})`$. A perda é a entropia cruzada média, $`L = -\tfrac{1}{n}\sum [\,y\ln p + (1-y)\ln(1-p)\,]`$, e o seu gradiente é $`\nabla L = \tfrac{1}{n} X'(p - y)`$, com $`X`$ tendo uma coluna de uns e uma coluna com $`x`$. Parta de $`\beta = (0, 0)`$ e use taxa de aprendizado $`\eta = 0{,}1`$.

- (a) Quais são as probabilidades iniciais $`p`$ e a perda inicial $`L`$? (1 ponto)
- (b) Calcule o gradiente $`\nabla L`$ (as duas componentes). (3 pontos)
- (c) Faça um passo, $`\beta \leftarrow \beta - \eta\,\nabla L`$. (1 ponto)
- (d) Calcule as novas probabilidades e a nova perda. A perda caiu? (3 pontos)
- (e) Por que o intercepto $`\beta_0`$ não saiu do zero neste passo? (1 ponto)
- (f) Interprete $`e^{\beta_1}`$ com o valor que você obteve. (1 ponto)

**D2. (Self-attention à mão, capítulos 12.9 e 12.10)** Três tokens com $`d_k = 2`$, $`Q = K = \begin{bmatrix}1&0\\1&1\\0&2\end{bmatrix}`$ e $`V = \begin{bmatrix}1&0\\0&1\\2&2\end{bmatrix}`$. A atenção é $`\text{softmax}(QK^\top/\sqrt{d_k})\,V`$.

- (a) Calcule a matriz $`QK^\top/\sqrt{d_k}`$ (3 × 3). (1 ponto)
- (b) Com máscara causal, quais são os pesos de atenção da linha 2 (token 2)? (2 pontos)
- (c) Com máscara causal, qual é o vetor de saída da linha 3 (token 3)? Mostre os pesos. (3 pontos)
- (d) Sem máscara, quais seriam os pesos da linha 1? Por que isso é um problema num modelo que gera texto? (2 pontos)
- (e) Se $`d_k = 64`$ e as componentes de $`q`$ e $`k`$ têm média 0 e variância 1, qual é o desvio padrão de $`q\cdot k`$ e o que a divisão por $`\sqrt{d_k}`$ faz? Por quanto se multiplica o tamanho da matriz de pesos quando o contexto passa de $`T = 1.024`$ para $`T = 4.096`$ tokens? (2 pontos)

**D3. (Escala de treino, capítulos 12.10 e 12.13)** Você quer estimar o treino de um modelo de 3 bilhões de parâmetros ($`N = 3 \times 10^9`$), seguindo a regra de Chinchilla de cerca de 20 tokens por parâmetro. Use $`C \approx 6ND`$ FLOPs. Uma GPU H100 entrega pico de 989 teraFLOP/s ($`989 \times 10^{12}`$), e você assume MFU (fração do pico realmente aproveitada) de 40%. Tem 64 GPUs e paga US$ 2 por hora-GPU (hipótese).

- (a) Quantos tokens $`D`$ e quantos FLOPs $`C`$ o treino exige? (3 pontos)
- (b) Quantas horas-GPU ele consome? Quantas horas e dias com as 64 GPUs? (3 pontos)
- (c) Qual é o custo em dólares? (1 ponto)
- (d) Quanta memória os parâmetros ocupam para uso (2 bytes por parâmetro) e para treino (cerca de 16 bytes por parâmetro)? Uma GPU de 24 GB comporta cada caso? (2 pontos)
- (e) Se o MFU real for de 20%, o que acontece com o tempo e o custo? (1 ponto)

## Parte 3. Práticas (30 pontos, 10 cada)

**P1. Séries do Banco Central em pandas (capítulos 10.8, 10.11, 10.13 e 10.14).** Use o ambiente do módulo 10 (Python 3.14, `pandas`, `matplotlib`, `ruff`). Na pasta `provas\bloco-d\p1`, escreva `juro_real_prova.py` que:

1. Lê `exercicios\m10\dados\selic_432_amostra.json` (meta Selic diária, em % ao ano) e `ipca_433_amostra.json` (IPCA mensal, em %). Monte o caminho com `Path.home() / "cursos" / "curso-ia"`, e trate `FileNotFoundError` com uma mensagem clara.
2. Converte `data` (dd/mm/aaaa) para data e `valor` (texto) para número. Leva a Selic para a frequência mensal com `resample("MS").last()` e junta com o IPCA, ficando com as linhas que têm os dois.
3. Calcula, para cada mês, a Selic mensal $`i_m = (1 + \text{selic}/100)^{1/12} - 1`$ e o juro real mensal $`(1 + i_m)/(1 + \pi/100) - 1`$ (em %, com $`\pi`$ o IPCA do mês) e o IPCA acumulado em 12 meses por composição (`rolling(12)`).
4. Imprime: o número de meses da tabela, a média do juro real mensal, o IPCA de 12 meses do último mês e o IPCA acumulado em todo o período.
5. Grava `juro_real.csv` no formato brasileiro (`;` como separador, vírgula decimal, `utf-8-sig`) e `juro_real.png`, com um gráfico da Selic (% a.a.) e do IPCA em 12 meses ao longo do tempo: título, unidade nos eixos, rótulo direto nas linhas e a fonte indicada.
6. Todas as funções têm type hints, e `ruff check` e `ruff format --check` passam sem erros.

**P2. Risco de crédito com scikit-learn (capítulos 11.5, 11.7, 11.11 e 11.13).** Use o ambiente do módulo 11 (`scikit-learn`, `pandas`, `numpy`). Na pasta `provas\bloco-d\p2`, copie `exercicios\m11\11.13\dados_credito.py` e escreva `credito_prova.py` que:

1. Carrega a base com `df = sintetica(n=20000, seed=11)` (a base sintética do projeto 11.13, sem download) e separa `y = df.pop("default")`. Cria duas variáveis: `atraso_max` (o máximo das 6 colunas `PAY_`) e `uso_limite` (`BILL_AMT1 / LIMIT_BAL`).
2. Separa 80% para treino e 20% para teste, estratificado, com `random_state=42`, **antes de qualquer ajuste**.
3. Treina três modelos: `DummyClassifier(strategy="prior")`; regressão logística com `StandardScaler` num `Pipeline` (`max_iter=1000`); e `RandomForestClassifier(n_estimators=200, min_samples_leaf=20, random_state=42, n_jobs=-1)`.
4. Calcula a AUC de cada um no teste e o intervalo de 95% por bootstrap (500 reamostragens do conjunto de teste, `np.random.default_rng(0)`). Calcula também a diferença de AUC floresta menos logit, com intervalo pelo mesmo bootstrap (as mesmas reamostras para os dois modelos).
5. Define o custo de um falso positivo (negar crédito a um bom pagador) como R$ 500 e o de um falso negativo (conceder a um inadimplente) como R$ 3.000. Calcula o limiar $`t^* = c_{FP}/(c_{FP}+c_{FN})`$ e o custo total no teste de cada modelo com o limiar 0,5 e com $`t^*`$.
6. Em `p2-conclusao.md` (6 a 10 linhas): qual modelo você usaria, se a diferença entre logit e floresta é real, o que o limiar por custo mudou e uma razão para não confiar cegamente nesse resultado.

**P3. Atenção e transformer em PyTorch (capítulos 12.9, 12.10 e 12.13).** Use o ambiente do módulo 12 (PyTorch para CPU). Na pasta `provas\bloco-d\p3`, escreva `atencao_prova.py` que:

1. Define `atencao(Q, K, V, causal=True)`, feita à mão com `softmax(QKᵀ/√d)V`, e a máscara causal com `-inf` no futuro. Devolve a saída e os pesos. Não use `scaled_dot_product_attention` dentro dela.
2. Roda a função com os $`Q`$, $`K`$ e $`V`$ da questão D2, com e sem máscara, e imprime pesos e saídas.
3. Compara, com `torch.manual_seed(0)` e tensores aleatórios de forma (2, 4, 5, 16), a sua função causal com `F.scaled_dot_product_attention(q, k, v, is_causal=True)` e imprime a maior diferença absoluta (deve ser menor que $`10^{-5}`$).
4. Copia a classe `Bloco` de `exercicios\m12\12.10\bloco_transformer.py` (só a classe). Para $`d = 96`$ e 4 cabeças, conta os parâmetros com `sum(p.numel() for p in bloco.parameters())` e compara com $`12d^2 + 13d`$. Verifica, com um teste, que mudar o último token da entrada não altera as saídas das posições anteriores.
5. Em `p3-contas.md`: o total de parâmetros de um GPT com vocabulário de 32.000, contexto de 256, $`d = 512`$ e 6 blocos, com cabeça de saída compartilhada com o embedding de tokens (soma: embedding de tokens + embedding de posições + blocos + LayerNorm final de $`2d`$). Diga também qual fração do total é o embedding de tokens.
