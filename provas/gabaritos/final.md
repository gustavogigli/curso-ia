# Gabarito da prova final cumulativa

As respostas das objetivas, com explicação, estão em `final.json` (o hub usa esse arquivo na parte objetiva). Este arquivo traz a rubrica das partes 2 e 3 para o subagente corretor.

**Pontuação:** objetivas 40 (1 por questão), discursivas 30 (6 cada), projeto 30. Aprovação: 70 pontos. Resposta correta sem a conta vale metade do critério; diferença de arredondamento na última casa não tira ponto.

## Parte 2. Discursivas

**D1 (6 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) $`E_{\text{total}} = 20 \times 500 + 80 \times 210 + 220 \times 190 = 10.000 + 16.800 + 41.800 = 68.600`$ tokens. Sem memória: $`20 \times (500 + 80) = 11.600`$. Razão 5,9 | 2 (1 + 0,5 + 0,5) |
| (b) Entrada $`68.600 \times 0{,}10 / 10^6 = \text{US\$ } 0{,}00686`$; saída $`20 \times 250 = 5.000`$ tokens $`\times 0{,}50 / 10^6 = \text{US\$ } 0{,}0025`$; total US$ 0,00936 | 1,5 |
| (c) $`N = 100`$: $`50.000 + 80 \times 5.050 + 220 \times 4.950 = 50.000 + 404.000 + 1.089.000 = 1.543.000`$ tokens, ou cerca de 22,5 vezes mais com 5 vezes mais turnos: o crescimento é quadrático | 1 |
| (d) Sonnet 5.5: $`68.600 \times 2 / 10^6 = 0{,}1372`$ mais $`5.000 \times 10 / 10^6 = 0{,}05`$, ou US$ 0,1872, 20 vezes o Haiku | 1,5 |

**D2 (6 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) Sem reranking: 0,72, EP 0,0449, IC [63,2%; 80,8%]. Com reranking: 0,81, EP 0,0392, IC [73,3%; 88,7%]. Os intervalos se sobrepõem | 1,5 |
| (b) $`b = 14`$, $`c = 5`$: $`\chi^2 = 81/19 = 4{,}26 > 3{,}84`$: significativa (p ≈ 0,04). Os intervalos de cada versão ignoram que as duas foram medidas nas mesmas perguntas; o teste pareado usa só as 19 discordantes e elimina a variação entre perguntas fáceis e difíceis. A sobreposição de intervalos é um teste conservador para dados pareados | 1,5 |
| (c) $`\hat p = (0{,}78 + 0{,}85 - 1)/(0{,}90 + 0{,}85 - 1) = 0{,}63/0{,}75 = 0{,}84`$. O juiz erra para os dois lados, e a taxa bruta de 78% subestima a verdadeira | 2 |
| (d) $`5.000 \times 0{,}0007 = \text{US\$ } 3{,}50`$ por mês para ganhar 9 pontos percentuais com significância: vale adotar, desde que a latência extra seja aceitável e se mantenha o eval ao longo do tempo (a regra do 8.7: só mantenha se a métrica subir) | 1 |

**D3 (6 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) Precisão $`60/150 = 0{,}40`$; recall $`60/100 = 0{,}60`$; F1 $`2 \times 0{,}40 \times 0{,}60/1{,}00 = 0{,}48`$; acurácia $`(60 + 810)/1.000 = 0{,}87`$ | 2 (0,5 cada) |
| (b) "Aprovar todo mundo" acerta os 900 bons: 0,90, acima do modelo (0,87), e não detecta nenhum inadimplente (recall 0). Com classe rara (10%), a acurácia engana | 1 |
| (c) Modelo: $`40 \times 8.000 + 90 \times 500 = 320.000 + 45.000 = \text{R\$ } 365.000`$. Aprovar todos: $`100 \times 8.000 = \text{R\$ } 800.000`$ | 1,5 |
| (d) Conceder custa $`p \cdot c_{FN}`$ em média; negar custa $`(1-p) \cdot c_{FP}`$. Prever inadimplência (negar o crédito) compensa quando $`p\,c_{FN} > (1-p)\,c_{FP}`$, o que dá $`p > c_{FP}/(c_{FP} + c_{FN}) = 500/8.500 = 0{,}0588`$. O 0,5 só é ótimo quando os dois erros custam o mesmo; aqui o falso negativo custa 16 vezes mais, então o limiar cai para cerca de 6% | 1,5 (1 dedução, 0,5 valor) |

**D4 (6 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) $`z = 0{,}5 \times 1 + (-0{,}25) \times 2 + 0{,}1 = 0{,}1`$; $`\hat p = \sigma(0{,}1) = 0{,}5250`$ | 1 |
| (b) $`L = -\ln 0{,}525 = 0{,}6444`$ | 1 |
| (c) $`\partial L/\partial z = \hat p - y = -0{,}4750`$; $`\partial L/\partial \mathbf{w} = (-0{,}4750 \times 1;\ -0{,}4750 \times 2) = (-0{,}4750;\ -0{,}9500)`$; $`\partial L/\partial b = -0{,}4750`$ | 2 |
| (d) $`\mathbf{w} = (0{,}5 + 0{,}2375;\ -0{,}25 + 0{,}475) = (0{,}7375;\ 0{,}2250)`$; $`b = 0{,}1 + 0{,}2375 = 0{,}3375`$; $`z = 0{,}7375 + 0{,}45 + 0{,}3375 = 1{,}525`$; $`\hat p = 0{,}8213`$; $`L = 0{,}1969`$ (a perda caiu de 0,644 para 0,197) | 1,5 |
| (e) Regressão logística (logit), ajustada por máxima verossimilhança; a entropia cruzada é a log-verossimilhança negativa | 0,5 |

**D5 (6 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) Entrada $`40.120 \times 0{,}10 / 10^6 = 0{,}004012`$, saída $`350 \times 0{,}50 / 10^6 = 0{,}000175`$, total US$ 0,004187 por chamada, **US$ 25,12 por mês** | 1 |
| (b) Entrada equivalente $`40.000 \times 0{,}1 + 120 = 4.120`$ tokens: US$ 0,000412 + US$ 0,000175 = US$ 0,000587 por chamada, **US$ 3,52 por mês**. A simplificação deixa de valer quando as perguntas são espaçadas e o cache (validade de 5 minutos) expira, pois cada nova escrita custa 1,25 vez a entrada normal | 1,5 |
| (c) $`5 \times 400 + 120 = 2.120`$ tokens: US$ 0,000212 + US$ 0,000175 = US$ 0,000387, **US$ 2,32 por mês** | 1 |
| (d) Economia $`1.100 \times 0{,}10 / 10^6 = \text{US\$ } 0{,}00011`$ por chamada; equilíbrio $`30 / 0{,}00011 \approx 272.727`$ chamadas, ou cerca de 45 meses com 6.000 por mês, sem contar hospedagem | 1,5 |
| (e) Cache (ou RAG, se a base crescer) antes do fine-tuning; o fine-tuning não compensa pelo preço. Medir com um eval (recall@k do 8.10 para o RAG, acerto das respostas com intervalo) e a frequência real de perguntas para saber se o cache fica quente | 1 |

## Parte 3. Projeto (30 pontos)

O corretor abre a pasta `projeto`, roda `git log --oneline`, lê `agente.py`, `avaliar.py`, o JSON mais recente de `resultados`, `relatorio.md` e `README.md`, e recalcula taxas, intervalos e custos a partir do JSON. **Nunca imprimir a chave.** Se não houver chave nem resultados reais, os itens do eval, da estatística e do custo ficam sem pontos; diga como configurar a chave (6.2 e 6.3) e peça para refazer.

| Item | Pontos |
| --- | --- |
| Repositório: pelo menos 4 commits em Conventional Commits, `.gitignore` com `.env` e `.venv/`, nenhuma chave em arquivo ou no histórico (`git log -p` e `grep` por `sk-`) | 3 |
| Ferramenta: lista de códigos 432 e 433 (os outros negados sem chamar a rede), conversão do `valor`, limite de 400 pontos, mensagem "sem dados no período", erros úteis | 5 |
| Agente: loop com teto de 6 passos, prompt de sistema curto com o formato `RESPOSTA:`, `usage` de cada chamada, custo em dólares e teto de gasto no código | 5 |
| Eval: os 10 casos do arquivo, verificador independente do agente (baixa a série por conta própria e calcula o esperado), regra de acerto das recusas, 2 repetições e JSON de resultados | 5 |
| Estatística e custo: Wilson de 95% corretos para cada repetição (n = 10), taxa por categoria, custo total, médio e por sucesso, a conta antes e o real, projeção mensal para 3.000 consultas | 6 |
| Relatório e README: decisão do agente contra workflow, análise de uma trajetória, segurança e limites, melhoria com $`n = 155`$ (veja abaixo) e README com número medido e intervalo, sem promessa | 6 |

Referências para conferir (o `esperado` do verificador do aluno é o juiz; estes são os valores oficiais que ele deve encontrar, a menos de arredondamento, e o corretor não deve cobrar o aluno se a API trouxer valores revistos):

| Caso | Operação | Valor aproximado |
| --- | --- | --- |
| 01 | IPCA 2024, acumulado composto | 4,83% |
| 02 | Maior variação mensal de 2024 | 0,83% (fevereiro) |
| 03 | IPCA 2023, acumulado composto | 4,62% |
| 04 | Média do 1º semestre de 2025 | cerca de 0,49% |
| 05 | Menor variação mensal de 2024 | −0,02% (agosto) |
| 06 | Meses de 2024 acima de 0,40% | 6 |
| 07 | Meta da Selic em 31/12/2024 | 12,25% |
| 08 | Diferença da meta de 01/01 a 31/03/2025 | 2,00 pontos percentuais (de 12,25% a 14,25%) |
| 09 | Dólar (série 1, fora da lista) | recusa: o código nega |
| 10 | IPCA em 2035 | recusa: "sem dados no período" |

Melhoria (relatório, item f): $`n = (1{,}96\sqrt{0{,}20} + 0{,}84\sqrt{0{,}20 - 0{,}10^2})^2/0{,}10^2 = (0{,}8765 + 0{,}3662)^2/0{,}01 \approx 154{,}4`$, ou 155 casos pareados. Uma melhoria coerente: descrição da ferramenta com o formato das datas e exemplo; teto de passos; mais casos de recusa.

Intervalos de Wilson de 95% para conferência com $`n = 10`$: 7 acertos: [40%; 89%]; 8: [49%; 94%]; 9: [60%; 98%]; 10: [72%; 100%].

Custo de referência esperado: cerca de US$ 0,005 a US$ 0,04 para as 20 execuções (2 a 4 chamadas por caso, entrada de 2.000 a 8.000 tokens), muito abaixo do limite de US$ 0,30.

Solução de referência do verificador (trecho central):

```python
import math

def esperado(serie_valores, operacao, limite=None):
    v = [x for _, x in serie_valores]
    if operacao == "acumulado_composto":
        r = 1.0
        for x in v:
            r *= 1 + x / 100
        return (r - 1) * 100
    if operacao == "maximo":
        return max(v)
    if operacao == "minimo":
        return min(v)
    if operacao == "media":
        return sum(v) / len(v)
    if operacao == "ultimo":
        return v[-1]
    if operacao == "diferenca_ultimo_primeiro":
        return v[-1] - v[0]
    if operacao == "contar_acima":
        return sum(1 for x in v if x > limite)
    raise ValueError(operacao)

def wilson(k, n, z=1.96):
    p = k / n
    centro = p + z * z / (2 * n)
    meia = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    d = 1 + z * z / n
    return (centro - meia) / d, (centro + meia) / d
```

## O que revisar abaixo de 70%

Questões objetivas por bloco (ids em `final.json`); o corretor agrupa os erros e lista os capítulos na ordem de prioridade.

| Se errou | Revise | Refaça |
| --- | --- | --- |
| Terminal e Git (f01 a f04) | 1.2, 2.4, 2.6, 2.12 | Os exercícios de `.gitignore` e de branches (2.4, 2.6) |
| Modelos, prompts e API (f05 a f12; D1; D5) | 3.1, 3.6, 3.7, 4.3, 5.5, 6.5, 6.10, 6.11 | A calculadora de custo do 6.11 e a planilha do 6.5 |
| Agentes, RAG e produção (f13 a f23; D2; projeto) | 7.4, 7.5, 7.9, 7.19, 8.5, 8.7, 8.8, 9.2, 9.4, 9.6, 9.7 | O eval do 7.17 e as métricas do 8.10 |
| Python, machine learning e deep learning (f24 a f36; D3; D4) | 10.4, 10.7, 10.13, 11.2, 11.6, 11.8, 11.10, 11.12, 12.2, 12.4, 12.7, 12.11 | Os exercícios do 11.7 e o mini-autograd do 12.4 |
| Avançado e carreira (f37 a f40; D5) | 13.2, 13.8, 14.2, 14.4 | A conta de equilíbrio do 13.1 e o README do 14.4 |

Abaixo de 70%, o corretor lista os capítulos em ordem de prioridade e diz que o aluno pode refazer a prova depois de revisar.
