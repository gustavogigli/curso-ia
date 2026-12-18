# Soluções do módulo 11. Machine learning clássico

Todas as saídas abaixo vêm dos scripts `solucao_11_X.py` de cada pasta, rodados com Python 3.14, scikit-learn 1.10.0, XGBoost 3.4.1 e LightGBM 4.7.0. Números com sorteio dependem das sementes fixadas nos scripts; em outra máquina a terceira casa decimal pode variar um pouco.

## 11.1 De MQO para machine learning

**Exercício 1 (básico).** Com `random_state` de 1 a 5, o EQM de teste do grau 1 foi 0,2749; 0,3034; 0,2549; 0,2791 e 0,2281. A amplitude é $`0{,}3034 - 0{,}2281 = 0{,}0753`$, cerca de 30% do valor médio. Com 36 observações de teste, uma única divisão é ruidosa: dá para "ganhar" ou "perder" de outro modelo só pela semente. Por isso o 11.5 usa validação cruzada.

**Exercício 2 (intermediário).**

```text
grau  1: R2 treino = 0.472 | R2 teste = 0.363
grau 10: R2 treino = 0.507 | R2 teste = 0.261
```

Nos dois casos o $`R^2`$ de teste fica abaixo do de treino (o treino sempre favorece o modelo). No grau 10 a distância é maior: o $`R^2`$ de treino sobe de 0,472 para 0,507 (ajuste de ruído), e o de teste cai de 0,363 para 0,261.

**Exercício 3 (desafio).**

```text
coef. educ com habilidade: 0.0645 | sem habilidade: 0.0937 | verdadeiro: 0.06
EQM teste com habilidade: 0.1641
EQM teste sem habilidade: 0.1748
```

Omitir a habilidade (que aumenta educação e salário) vicia o coeficiente da educação para cima (0,094 contra o verdadeiro 0,06): para **inferência**, o resultado é errado em 56%. Para **previsão**, o EQM de teste sobe só de 0,1641 para 0,1748 (6,5%), porque a educação carrega parte da informação da habilidade. Explicar e prever são problemas diferentes.

## 11.2 Regressão: solução fechada e gradiente

**Exercício 1.** $`X'X = \begin{pmatrix}3 & 6\\6 & 14\end{pmatrix}`$, $`X'y = (8;\ 18)`$. Determinante: $`42 - 36 = 6`$. $`\hat{\beta} = \frac{1}{6}\begin{pmatrix}14 & -6\\-6 & 3\end{pmatrix}\begin{pmatrix}8\\18\end{pmatrix} = \frac{1}{6}(112 - 108;\ -48 + 54) = (0{,}667;\ 1)`$. Confere com `np.linalg.solve`: `[0.667 1.]`.

**Exercício 2.**

| $`\eta`$ | Fator $`\lvert 1-2\eta\rvert`$ | Iterações até $`\lvert grad\rvert < 10^{-6}`$ |
| --- | --- | --- |
| 0,05 | 0,90 | 138 |
| 0,30 | 0,40 | 16 |
| 0,50 | 0,00 | 1 (o passo exato) |
| 0,90 | 0,80 | 66 |
| 1,00 | 1,00 | não converge (oscila entre 0 e 2,0125) |
| 1,10 | 1,20 | diverge (os números explodem) |

O erro encolhe por $`\lvert 1 - 2\eta \rvert`$ a cada passo: quanto mais perto de 0, mais rápido. Em $`\eta = 0{,}5`$ (o inverso da curvatura, que aqui é 2) a convergência é de um passo; acima de 1, diverge.

**Exercício 3.**

```text
número de condição de X'X: 3.53e+08
solve : [  1.001 -57.51   60.516]
lstsq : [  1.001 -57.51   60.516]
soma dos coef. de a e b (o que os dados identificam): 3.007
GD lr=0.01: [1.    1.503 1.503] EQM=0.0100
GD lr=0.1: [1.    1.503 1.503] EQM=0.0100
```

Como $`b \approx a`$, os dados só identificam a **soma** dos coeficientes (3,007, perto do verdadeiro $`2 + 1 = 3`$). A solução fechada, mal condicionada (número de condição de $`3{,}5 \times 10^8`$), escolhe uma divisão instável ($`-57{,}5`$ e $`60{,}5`$). O gradiente descendente, partindo de zero, mexe nas duas coordenadas em passos iguais (as colunas são quase idênticas), então termina com $`1{,}503`$ em cada: a solução de menor norma, igual à que o Ridge (11.4) favoreceria. O EQM é o mesmo (0,0100) nas duas soluções.

## 11.3 Treino, validação e teste

**Exercício 1.** Com $`\sigma = 0{,}6`$, o piso é $`\sigma^2 = 0{,}36`$. O EQM de validação do grau 5 foi 0,3633 (e 0,0880 com $`\sigma = 0{,}3`$, para piso 0,09): o erro do modelo bom fica colado no piso, porque o que sobra é ruído que nenhum modelo remove.

**Exercício 2.** Variância do grau 9 em $`x_0 = 0{,}25`$: 0,0176 com $`n = 40`$ e 0,0012 com $`n = 400`$ (cai 15 vezes). O viés quase não muda porque o grau 9 já é flexível o bastante para a senoide (viés² perto de zero nos dois casos): mais dados reduzem variância, não viés.

**Exercício 3.**

```text
grau | viés² | variância | total
   1 | 0.1818 | 0.0172 | 0.2891
   2 | 0.1817 | 0.0335 | 0.3052
   3 | 0.0037 | 0.0105 | 0.1043
   4 | 0.0037 | 0.0141 | 0.1077
   5 | 0.0002 | 0.0180 | 0.1082
   6 | 0.0001 | 0.0335 | 0.1236
   7 | 0.0011 | 0.1730 | 0.2641
   8 | 0.0037 | 0.3970 | 0.4908
   9 | 0.0060 | 0.8809 | 0.9769
  10 | 0.0007 | 0.0865 | 0.1772
  11 | 0.0059 | 0.7526 | 0.8486
  12 | 0.0026 | 4.9689 | 5.0615
grau com menor erro total: 3
```

O erro total é mínimo no grau 3. Graus 1 e 2 têm viés alto (a senoide precisa de pelo menos um termo cúbico); a partir do grau 6 a variância dispara. Nos graus mais altos as potências de $`x`$ ficam quase colineares e o ajuste fica numericamente instável nas bordas (por isso a variância não é monótona: o grau 10 sai menor que o 9 só por flutuação das 200 amostras). Isso motiva a regularização do 11.4.

## 11.4 Ridge e Lasso

**Exercício 1.** Ridge com $`\lambda = 2`$: divide por $`1 + 2 = 3`$: $`(0{,}667;\ -0{,}4;\ 0{,}3;\ 0{,}033)`$. Lasso com $`\lambda = 0{,}5`$: $`(1{,}5;\ -0{,}7;\ 0{,}4;\ 0)`$ (o 0,1 vira zero). Lasso com $`\lambda = 2`$: $`(0;\ 0;\ 0;\ 0)`$, pois o maior $`\lvert b \rvert`$ é 2 e $`\max(2 - 2, 0) = 0`$. O Lasso zera tudo quando $`\lambda \ge \max \lvert b_j \rvert`$.

**Exercício 2.**

| $`\lambda`$ | $`\hat{\beta}`$ | Soma | Número de condição |
| --- | --- | --- | --- |
| 0 | $`(-1{,}2441;\ 1{,}1356)`$ | $`-0{,}1085`$ | 37.941 |
| 0,01 | $`(-0{,}2047;\ 0{,}6151)`$ | 0,4104 | 10.731 |
| 0,1 | $`(0{,}1501;\ 0{,}4371)`$ | 0,5872 | 1.440 |
| 1 | $`(0{,}1982;\ 0{,}4100)`$ | 0,6081 | 150 |
| 10 | $`(0{,}1918;\ 0{,}3844)`$ | 0,5762 | 16 |
| 100 | $`(0{,}1230;\ 0{,}2457)`$ | 0,3686 | 2,5 |

Quanto maior o $`\lambda`$, melhor o condicionamento (o menor autovalor de $`X'X + \lambda I`$ sobe) e mais estáveis os coeficientes. A soma varia pouco entre $`\lambda`$ = 0,1 e 10 (a parte que os dados identificam) e só cai quando o encolhimento passa a pesar.

**Exercício 3.**

```text
freq. de seleção das 4 verdadeiras: [1. 1. 1. 1.]
maior freq. entre as 36 falsas: 0.97 | média: 0.47
falsas selecionadas em mais de 50% das reamostras: 14
ElasticNet: l1_ratio escolhido = 1.0 | não nulos: 6
```

As 4 variáveis verdadeiras são sempre escolhidas, mas 14 das 36 falsas aparecem em mais da metade das reamostras (e uma em 97%): o `LassoCV` tende a escolher um `alpha` pequeno e incluir falsas (parte disso vem de o bootstrap duplicar observações dentro da validação cruzada). Conclusão: o conjunto selecionado pelo Lasso é instável; use-o para prever, não para afirmar "estas são as variáveis que importam". O `ElasticNetCV` escolheu `l1_ratio = 1,0` (Lasso puro), com 6 coeficientes não nulos na amostra original.

## 11.5 Validação cruzada

**Exercício 1.**

```text
KFold(4), 8 observações:
dobra 1: treino=[2 3 4 5 6 7] validação=[0 1]
dobra 2: treino=[0 1 4 5 6 7] validação=[2 3]
dobra 3: treino=[0 1 2 3 6 7] validação=[4 5]
dobra 4: treino=[0 1 2 3 4 5] validação=[6 7]
TimeSeriesSplit(3), 8 observações:
1: treino=[0 1] validação=[2 3]
2: treino=[0 1 2 3] validação=[4 5]
3: treino=[0 1 2 3 4 5] validação=[6 7]
```

**Exercício 2.** RMSE por `min_samples_leaf`: 1 → 0,514; 5 → 0,494; **20 → 0,484**; 50 → 0,523. Vence 20 (folhas maiores suavizam o ruído), mas o Ridge do capítulo (RMSE 0,445) ainda é melhor: nesta série, o processo é linear, e um modelo linear regularizado vence a floresta.

**Exercício 3.**

| `alpha` | RMSE | Erro padrão |
| --- | --- | --- |
| 0,01 | 0,4452 | 0,1209 |
| 1 | 0,4451 | 0,1209 |
| 10 | 0,4464 | 0,1219 |
| 100 | 0,4685 | 0,1333 |
| 1000 | 0,5074 | 0,1440 |
| 3000 | 0,5159 | 0,1449 |

O mínimo está em `alpha` = 1 (0,4451). O limite de 1 erro padrão é $`0{,}4451 + 0{,}1209 = 0{,}566`$, e **todos** os valores testados ficam abaixo dele, então a regra escolhe o maior da grade (3000), o modelo praticamente constante. Isso é um sinal de alerta, não de sabedoria: o erro padrão é grande porque as dobras são muito heterogêneas (RMSE de 0,22 a 0,82, por causa da mudança de regime), então a regra não consegue distinguir os modelos. Resposta honesta: aqui a regra do erro padrão não é informativa; reporte o `alpha` de menor RMSE (1) e a dispersão entre dobras.

## 11.6 Regressão logística

**Exercício 1.** Com $`\beta = (-2;\ 0{,}5)`$: $`p = (0{,}1192;\ 0{,}1824;\ 0{,}2689;\ 0{,}3775;\ 0{,}5;\ 0{,}6225;\ 0{,}7311;\ 0{,}8176)`$. Log-verossimilhança: $`-3{,}2976`$ (melhor que $`-5{,}5452`$ em $`\beta = 0`$, mas ainda abaixo do máximo). Gradiente $`(0{,}3808;\ 3{,}9254)`$: longe de zero, principalmente na inclinação; o ótimo é $`(-4{,}488;\ 1{,}2823)`$, bem mais inclinado.

**Exercício 2.**

| Método | Iterações até gradiente < $`10^{-6}`$ |
| --- | --- |
| Subida do gradiente, $`\eta = 0{,}01`$ | 13.219 |
| Subida do gradiente, $`\eta = 0{,}05`$ | 2.638 |
| Subida do gradiente, $`\eta = 0{,}1`$ | 1.315 |
| Newton | 6 |

O Newton usa a Hessiana $`X'WX`$ (a curvatura) para escolher direção e tamanho do passo; o gradiente simples usa um passo fixo e sofre com a escala das variáveis. Todos chegam a $`(-4{,}488;\ 1{,}2823)`$, o máximo único (a log-verossimilhança é côncava).

**Exercício 3.**

```text
MPL previsões fora de [0,1]: 183 de 2000 | mín -0.31 máx 0.919
coef. MPL de atrasos: 0.1121 | efeito marginal médio do logit: 0.0972
statsmodels get_margeff: [-0.0491  0.0972  0.0726]
```

O modelo de probabilidade linear gera 183 previsões (9,2%) fora de [0, 1], com mínimo de $`-0{,}31`$. Seu coeficiente para atrasos (0,112) é maior que o efeito marginal médio do logit (0,097): o MPL força um efeito constante, e como o logit tem efeito menor nas caudas (onde $`p`$ está perto de 0 ou 1), o efeito médio é menor. O `get_margeff()` do `statsmodels` confirma 0,0972.

## 11.7 Métricas

**Exercício 1.** Acurácia $`= 955/1000 = 0{,}955`$; precisão $`= 45/60 = 0{,}750`$; recall $`= 45/75 = 0{,}600`$; F1 $`= 0{,}667`$; especificidade $`= 910/925 = 0{,}984`$. O modelo "ninguém inadimplente" acerta 92,5%: a acurácia de 95,5% ganha só 3 pontos dele, enquanto o recall mostra que 40% dos inadimplentes escapam.

**Exercício 2.** Positivos (0,8; 0,6; 0,6; 0,3) contra negativos (0,7; 0,6; 0,2; 0,1; 0,1). Contagem de 20 pares: o 0,8 vence os 5 (5); cada 0,6 vence 0,7? não; empata com 0,6 (0,5); vence 0,2; 0,1; 0,1 (3), total 3,5 por 0,6, ou 7 nos dois; o 0,3 vence 0,2; 0,1; 0,1 (3). Soma $`= 5 + 7 + 3 = 15`$ e $`AUC = 15/20 = 0{,}75`$. Confere com `roc_auc_score`: 0,75.

**Exercício 3.**

```text
custo FN=10: limiar ótimo = 0.10 custo = 3028 (limiar 0,5: 3923)
custo FN=20: limiar ótimo = 0.04 custo = 4509 (limiar 0,5: 7843)
limiar que maximiza F1: 0.15 (F1 = 0.250)
AUC=0.722 Gini=0.444 KS=0.328
```

Com $`c_{FN} = 10`$ o limiar ótimo é 0,10 (teoria: $`1/11 = 0{,}09`$); com 20, cai a 0,04 ($`1/21 = 0{,}05`$): quanto mais caro o calote, mais baixo o limiar. O F1 pede 0,15, entre os dois, porque o F1 trata os dois erros como igualmente graves, o que não é o caso aqui. Gini $`= 2 \times 0{,}722 - 1 = 0{,}444`$; KS = 0,328.

## 11.8 Árvores de decisão

**Exercício 1.** Nó 30/70: Gini 0,42, entropia 0,881. Nó 50/50: Gini 0,50, entropia 1,000. Nó 0/100: Gini 0, entropia 0. Corte A: Gini ponderado $`0{,}4 \times 0{,}2188 + 0{,}6 \times 0{,}1528 = 0{,}1792`$, ganho 0,3008. Corte B: $`0{,}5 \times 0{,}48 + 0{,}5 \times 0{,}32 = 0{,}40`$, ganho 0,08. O corte A é muito melhor.

**Exercício 2.** O melhor `ccp_alpha` por CV foi 0,0013, com 10 folhas e AUC de CV 0,734. No teste: **AUC 0,767**, melhor que a árvore sem poda (0,593) e que a de `min_samples_leaf=40` (0,750 do capítulo). A poda remove ramos que melhoram o treino sem pagar pelo número de folhas.

**Exercício 3.** A função:

```python
def melhor_corte(x, y):
    ordem = np.argsort(x); xs, ys = x[ordem], y[ordem]
    melhor = (np.inf, None)
    for i in range(1, len(xs)):
        if xs[i] == xs[i-1]: continue
        e, d = ys[:i], ys[i:]
        imp = (len(e) * gini([(e == 0).sum(), (e == 1).sum()]) + len(d) * gini([(d == 0).sum(), (d == 1).sum()])) / len(ys)
        if imp < melhor[0]: melhor = (imp, (xs[i] + xs[i-1]) / 2)
    return melhor
```

Resultados: `divida_renda` corte 0,5044 (Gini 0,2576); `atrasos` corte 0,5000 (**0,2542**, o menor); `renda` corte 5,372 (0,2683). A raiz do scikit-learn: `atrasos` com limite 0,5, igual.

## 11.9 Random forest

**Exercício 1.** Com $`\rho = 0{,}5`$ e $`\sigma^2 = 1`$: $`B = 10`$ dá 0,55; $`B = 100`$ dá 0,505; $`B = 10^6`$ dá 0,5. O piso é $`\rho\sigma^2 = 0{,}5`$. Para baixá-lo, é preciso reduzir a correlação entre as árvores: sortear menos variáveis por corte (`max_features` menor) ou usar subamostras menores.

**Exercício 2.** O AUC OOB cresce de cerca de 0,765 (10 árvores) para 0,79 a 0,80 (300 árvores) e acompanha o AUC de teste (0,79 a 0,81) com uma diferença de 0,01 a 0,03. `max_features` entre 1 e 4 muda pouco; com 300 árvores, a combinação mais estável é `max_features` = 1 ou 2 (OOB 0,800 e 0,795; teste 0,810 e 0,808). Com apenas 10 árvores, tudo é mais ruidoso, e o OOB subestima o teste porque cada observação é prevista por poucas árvores.

**Exercício 3.**

```text
impureza  [relevante, ruído]: [0.076 0.924]
permutação [relevante, ruído]: [ 0.073 -0.01 ]
```

A importância por impureza atribui **92% ao ruído** contínuo e só 8% à variável binária que realmente importa: a variável contínua oferece muitos pontos de corte e árvores profundas (sem limite de folha) os usam para decorar o treino. A permutação, no teste, acerta: derruba a AUC em 0,073 ao embaralhar a variável relevante e em $`-0{,}010`$ (zero) ao embaralhar o ruído.

## 11.10 Gradient boosting

**Exercício 1.** Resíduos de $`F_1`$: $`y - F_1 = (-1{,}525;\ -1{,}025;\ -0{,}65;\ 1{,}35;\ 1{,}85)`$. Corte em 3,5: média da esquerda $`= (-1{,}525 - 1{,}025 - 0{,}65)/3 = -1{,}0667`$; da direita $`= (1{,}35 + 1{,}85)/2 = 1{,}6`$. $`F_2 = F_1 + 0{,}5 \times`$ valor da folha $`= (3{,}992;\ 3{,}992;\ 6{,}117;\ 7{,}45;\ 7{,}45)`$.

**Exercício 2.**

| `learning_rate` | Rodadas até parar | AUC validação | AUC teste |
| --- | --- | --- | --- |
| 0,3 | 19 | 0,7984 | 0,8181 |
| 0,1 | 63 | 0,8018 | 0,8235 |
| 0,03 | 168 | 0,8020 | 0,8220 |

Taxa menor pede mais árvores (168 contra 19: mais tempo de treino), mas generaliza melhor ou igual: de 0,3 para 0,1 a AUC de teste sobe 0,005; de 0,1 para 0,03, não melhora (dentro do ruído). Em geral, 0,05 a 0,1 com parada antecipada é um bom ponto de partida.

**Exercício 3.**

| $`\lambda`$ | $`w_E`$ | $`w_D`$ | Ganho | XGBoost prevê (menos $`F_0`$) |
| --- | --- | --- | --- | --- |
| 0 | $`-2{,}55`$ | 1,70 | 10,8375 | $`-2{,}55`$ e 1,70 |
| 1 | $`-1{,}70`$ | 1,275 | 7,5863 | $`-1{,}70`$ e 1,275 |
| 5 | $`-0{,}7286`$ | 0,6375 | 3,4835 | $`-0{,}7286`$ e 0,6375 |

Com $`G_E = 5{,}1`$, $`H_E = 2`$, $`G_D = -5{,}1`$, $`H_D = 3`$: $`w = -G/(H + \lambda)`$. Para $`\lambda = 5`$, $`w_E = -5{,}1/7 = -0{,}7286`$ e $`w_D = 5{,}1/8 = 0{,}6375`$. O XGBoost reproduz exatamente os pesos da fórmula: o $`\lambda`$ encolhe as folhas e reduz o ganho do corte.

## 11.11 Features e pipelines

**Exercício 1.** Média 4.000; desvio (divisor $`n`$) 1.870,83; $`z = (-1{,}069;\ -0{,}535;\ 0;\ 1{,}604)`$, igual ao `StandardScaler`. One-hot com colunas (MG, RJ, SP): SP $`\to`$ (0, 0, 1); RJ $`\to`$ (0, 1, 0); MG $`\to`$ (1, 0, 0); SP $`\to`$ (0, 0, 1).

**Exercício 2.** AUC de CV: logit 0,721 ± 0,042; floresta 0,706 ± 0,039. O logit vence porque a relação com `divida_renda` é linear nos dados simulados. A floresta não precisa de padronização porque cada corte compara valores de **uma** variável por vez: só importa a ordem, e a escala não a altera.

**Exercício 3.** Com `log1p` na renda e indicador de faltante, a AUC de teste fica em 0,72 (sem ganho material: a renda tem efeito pequeno no gerador). Importâncias por permutação nas colunas originais: `divida_renda` 0,180; `renda` 0,016; `escolaridade` 0,016; `estado` 0,003; `idade` 0,000 (`idade` não entra no gerador). A coluna que mais importa é a razão dívida/renda, e a permutação, calculada sobre o pipeline, devolve os nomes originais das colunas (e não os das colunas após o one-hot).

## 11.12 k-means e PCA

**Exercício 1.** Com centróides iniciais $`(2,1)`$ e $`(9,8)`$, a atribuição da iteração 1 já separa os dois grupos certos e os centróides vão a $`(2{,}5;\ 1{,}5)`$ e $`(8{,}5;\ 7{,}5)`$; a iteração 2 confirma que nada muda. Foi **1 iteração** de trabalho, contra 2 com os centróides ruins do capítulo (que passaram por uma inércia de 80,6 antes de chegar a 2,0). A inicialização importa.

**Exercício 2.** Variâncias das colunas: 54,0 (renda), 0,022 (uso do limite) e 99,1 (compras). Sem padronizar, a PCA explica 97% no PC1, cujo peso está em compras (0,81) e renda (0,59): as variáveis de maior variância. Padronizada: 74,7%, 23,1% e 2,2%, e o PC1 é uma mistura das três (0,64; −0,45; 0,63). A PCA bruta só enxerga as escalas das variáveis, não a estrutura.

**Exercício 3.**

| Componentes | RMSE de reconstrução |
| --- | --- |
| 1 | 0,0215 |
| 2 | 0,0096 |
| 3 | 0,0079 |

O desvio dos dados originais é 0,1107. Um componente (nível) reduz o erro em 80%; três (nível, inclinação, curvatura) deixam só 0,0079, que é essencialmente o ruído que o gerador adicionou (0,01). O k-means sobre os 3 escores dá silhouette de 0,526 ($`k = 2`$), 0,466 ($`k = 3`$) e 0,445 ($`k = 4`$): as variações diárias formam uma única nuvem (não há grupos naturais), então a silhouette só decresce com $`k`$. Um exemplo de que k-means sempre devolve grupos, mesmo quando não existem.

## 11.13 Projeto de crédito

**Exercício 1.** A tabela de modelos com a base sintética está no capítulo: o XGBoost não supera o logit (diferença pareada $`+0{,}000`$, IC95% de $`-0{,}006`$ a $`+0{,}005`$, que contém zero). Com a base real, rode o script e use o IC da diferença para responder; se o intervalo não contiver zero, o ganho é estatisticamente distinguível.

**Exercício 2.** Resultados com a base sintética (XGBoost com 200 árvores e validação de 3 dobras, para ser mais rápido):

```text
c_FN= 3: limiar escolhido no treino=0.24 (teórico 0.25) | custo no teste=2940 | com limiar 0,5=3172
c_FN= 5: limiar escolhido no treino=0.17 (teórico 0.17) | custo no teste=3880 | com limiar 0,5=5198
c_FN=10: limiar escolhido no treino=0.09 (teórico 0.09) | custo no teste=4473 | com limiar 0,5=10263
```

O limiar escolhido no treino acompanha o teórico $`1/(1 + c_{FN})`$ (as probabilidades estão bem calibradas). Quanto mais caro o calote, mais baixo o limiar e maior a economia sobre o 0,5: de 7% ($`c_{FN} = 3`$) a 56% ($`c_{FN} = 10`$).

**Exercício 3.**

```text
AUC com todas as variáveis: 0.716
AUC sem SEX e MARRIAGE:     0.715
SEX=1: n=2415 inadimplência=0.212 AUC=0.734 taxa de recusa (p >= 0.17)=0.517
SEX=2: n=3585 inadimplência=0.225 AUC=0.705 taxa de recusa (p >= 0.17)=0.518
```

Remover `SEX` e `MARRIAGE` custa 0,001 de AUC (nesta base sintética, em que elas não têm efeito no gerador; **na base real, meça**). As taxas de recusa são iguais entre os sexos (51,7% e 51,8%), mas a AUC difere (0,734 contra 0,705): o modelo ordena melhor um grupo que o outro. Num banco real: (1) excluiria os atributos sensíveis, (2) monitoraria AUC, taxa de recusa e inadimplência observada por grupo a cada safra, e (3) manteria um processo de revisão humana das recusas, conforme a LGPD (capítulo 9.6).
