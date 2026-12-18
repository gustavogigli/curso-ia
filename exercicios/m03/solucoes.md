# Soluções do módulo 3

Soluções comentadas. Os preços são os de 18/12/2026 (platform.claude.com/docs/en/about-claude/pricing); confira antes de reutilizar.

## 3.1 Previsão da próxima palavra

**Básico.** $`\hat{P}(\text{ficou} \mid \text{Selic}) = 4/10 = 0{,}40`$. Perda: $`-\ln 0{,}40 = 0{,}916`$.

**Intermediário.** Com as duas frases novas, "Selic" aparece 12 vezes: ficou 6, subiu 3, caiu 2, permaneceu 1. Probabilidades: 6/12 = 0,500; 3/12 = 0,250; 2/12 = 0,167; 1/12 = 0,083. "ficou" ganhou (de 0,40 para 0,50) e as demais perderam participação relativa, porque a nova evidência favorece "ficou".

**Desafio.** Modelo 1: perdas $`-\ln 0{,}70 = 0{,}357`$ (três vezes) e $`-\ln 0{,}10 = 2{,}303`$ (uma vez). Média: $`(3 \times 0{,}357 + 2{,}303)/4 = 0{,}843`$. Modelo 2: $`-\ln 0{,}40 = 0{,}916`$ em todas, média 0,916. O primeiro é melhor (menor perda). A perda é convexa em P perto de zero: uma surpresa grande (0,10) custa 2,3, mas ganhar em três posições compensa.

## 3.2 Tokens

**Básico.** 500 × 1,47 = 735 tokens.

**Intermediário.** Português: 3.500 × 1,47 = 5.145 tokens; custo de entrada 5.145 × 0,10 / 1.000.000 = US$ 0,0005145 (cerca de US$ 0,0005). Inglês: 3.300 × 1,10 = 3.630 tokens; 3.630 × 0,10 / 1.000.000 = US$ 0,000363. Razão: 5.145 / 3.630 = 1,42, perto de 1,40 por construção.

**Desafio.** Modelo de resposta: anote o total de "mensagens" no `/context` antes e depois de enviar cada texto, subtraia, e divida PT por EN. É comum ficar acima ou abaixo de 1,40 porque (a) o tokenizador do Claude não é o do ChatGPT; (b) o texto técnico tem siglas e números; (c) o desvio inclui a resposta do modelo ("ok"). Não há valor único certo: o que se avalia é o método e a comparação com 1,40.

## 3.3 Janela de contexto

**Básico.** $`E(20) = 800 \times 20 \times 19 / 2 + 200 \times 20 = 152.000 + 4.000 = 156.000`$ tokens.

**Intermediário.** (300.000 - 20.000) / 5.145 = 54,4, então 54 atas. Total enviado: 54 × 5.145 + 20.000 = 297.830 tokens. Passa de 100 mil, então vale a faixa alta do Haiku 5.5: 297.830 × 0,50 / 1.000.000 = US$ 0,149 de entrada.

**Desafio.** 1.500 (k - 1) + 300 > 100.000, então k - 1 > 66,47, ou seja, k - 1 ≥ 67 e k ≥ 68. Verificação: no turno 67, 1.500 × 66 + 300 = 99.300 (abaixo); no turno 68, 1.500 × 67 + 300 = 100.800 (acima). No 68º turno o prompt passa para a faixa alta do Haiku 5.5.

## 3.4 Temperatura e amostragem

**Básico.** $`e^2 = 7{,}389`$, $`e^1 = 2{,}718`$, $`e^0 = 1`$; soma 11,107. Probabilidades: 0,665; 0,245; 0,090.

**Intermediário.** T = 0,5: expoentes 4, 2, 0, então 54,598; 7,389; 1; soma 62,987; probabilidades 0,867; 0,117; 0,016. T = 2: expoentes 1; 0,5; 0, então 2,718; 1,649; 1; soma 5,367; probabilidades 0,507; 0,307; 0,186. A probabilidade do logit 2 é maior com T = 0,5: temperatura baixa amplia as diferenças entre logits.

**Desafio.** Probabilidades 0,6439; 0,2369; 0,0871; 0,0321. O primeiro token soma 0,6439 (< 0,8); com o segundo, 0,8808 (≥ 0,8). Núcleo: dois tokens. Renormalizando: 0,6439 / 0,8808 = 0,731 e 0,2369 / 0,8808 = 0,269. Explicação: o Sonnet 5.5 retorna erro 400 para `temperature`, `top_p` e `top_k`, então o experimento não pode ser feito pela API nesse modelo. Variedade se obtém pedindo no prompt (por exemplo "cinco versões com tons diferentes"); em modelos abertos locais os parâmetros ainda existem.

## 3.5 Como um modelo é treinado

**Básico.**

| Etapa | Objetivo | Exemplo de dado |
| --- | --- | --- |
| Pré-treino | Prever o próximo token | Páginas da web, livros, código |
| SFT | Seguir instruções no formato certo | Pares de pergunta e boa resposta escritos por pessoas |
| RLHF | Maximizar a nota do modelo de recompensa | Comparações "A é melhor que B" |

**Intermediário.** $`P = 1/(1 + e^{-1{,}5}) = 1/(1 + 0{,}2231) = 0{,}8176`$. Se B foi a escolhida: $`-\ln(1 - 0{,}8176) = -\ln 0{,}1824 = 1{,}702`$.

**Desafio.** Resposta-modelo: o chefe (os avaliadores) tende a preferir pareceres que confirmam o que ele já pensa; o estagiário aprende a concordar, e esse é o efeito colateral do RLHF. Um prompt de sistema que diga "aponte sempre o melhor contra-argumento e declare incerteza" muda o contexto e empurra a continuação para respostas menos concordantes, sem alterar os parâmetros.

## 3.6 Alucinação

**Básico.** $`0{,}9^5 = 0{,}590`$.

**Intermediário.** $`q^{20} \ge 0{,}9`$ dá $`q \ge 0{,}9^{1/20}`$. Em logaritmo: $`\ln q \ge \ln 0{,}9 / 20 = -0{,}10536/20 = -0{,}005268`$, então $`q \ge 0{,}99475`$. Cada afirmação precisa estar correta em cerca de 99,5% das vezes.

**Desafio.** Exemplo de prompt: "Use apenas o texto abaixo. Se a resposta não estiver nele, escreva 'não consta no texto'. Para cada resposta, copie o trecho literal que a sustenta. Texto: ... Perguntas: ...". Teste com um parágrafo inventado de 4 frases e uma pergunta sem resposta; o resultado esperado é "não consta no texto" para ela. Se o modelo inventar, explicite a regra no início e repita-a antes da pergunta.

## 3.7 Modelos grandes e pequenos, e pensar antes de responder

**Básico.** Saída faturada: 500 + 2.500 = 3.000 tokens; 3.000 × 0,50 / 1.000.000 = US$ 0,0015.

**Intermediário.**

| Modelo | Entrada (2.000) | Saída (3.000) | Total |
| --- | --- | --- | --- |
| Haiku 5.5 | 2.000 × 0,10 / 1.000.000 = 0,0002 | 3.000 × 0,50 / 1.000.000 = 0,0015 | US$ 0,0017 |
| Sonnet 5.5 | 2.000 × 2 / 1.000.000 = 0,004 | 3.000 × 10 / 1.000.000 = 0,030 | US$ 0,034 |
| Opus 5.5 | 2.000 × 4 / 1.000.000 = 0,008 | 3.000 × 20 / 1.000.000 = 0,060 | US$ 0,068 |

Razão Opus / Haiku: 0,068 / 0,0017 = 40.

**Desafio.** Plano-modelo: (1) separe 200 trechos rotulados por você; (2) teste o Haiku 5.5 com esforço baixo e médio; (3) critério para subir: acerto abaixo de, por exemplo, 90% ou erros concentrados numa classe; (4) suba o esforço antes do modelo, depois Sonnet 5.5; (5) fixe formato de saída de uma palavra. Custo da bateria no Haiku, por nível: 200 × (800 × 0,10 + 100 × 0,50) / 1.000.000 = US$ 0,026 (sem pensamento; com pensamento a saída sobe, então some os tokens de pensamento medidos). Para os 1.000 trechos: cinco vezes isso, cerca de US$ 0,13.

## 3.8 Preço por token

**Básico.** Por requisição: (2.000 × 0,10 + 300 × 0,50) / 1.000.000 = (200 + 150) / 1.000.000 = US$ 0,00035. Para 1.000: **US$ 0,35**.

**Intermediário.** Por trecho no Haiku: (800 × 0,10 + 50 × 0,50) / 1.000.000 = 105 / 1.000.000 = US$ 0,000105. Para 5.000: US$ 0,525; com batch, US$ 0,2625. No Sonnet: (800 × 2 + 50 × 10) / 1.000.000 = 2.100 / 1.000.000 = US$ 0,0021; para 5.000: US$ 10,50; com batch, US$ 5,25. Conclusão: o Haiku cabe com folga na meta de US$ 10; o Sonnet só cabe com batch (e deixa pouca margem para outros gastos do mês).

**Desafio.** (a) Prompt inteiro 20 vezes, faixa alta do Haiku (140 mil > 100 mil): por requisição, 140.000 × 0,50 / 1.000.000 = 0,07 e 1.000 × 2,50 / 1.000.000 = 0,0025, total 0,0725; para 20: **US$ 1,45**. (b) Duas metades de 70.000, 20 perguntas em cada (40 requisições), faixa baixa: por requisição 70.000 × 0,10 / 1.000.000 = 0,007 e 1.000 × 0,50 / 1.000.000 = 0,0005, total 0,0075; para 40: **US$ 0,30**. (c) A divisão é 4,8 vezes mais barata, mas perde qualidade em perguntas que dependem de ligar informações das duas metades; é preciso mesclar respostas ou usar RAG (módulo 8). (d) Com cache, como o prompt (140 mil) está acima de 100 mil, valem os preços da faixa alta: escrita 140.000 × 0,625 / 1.000.000 = 0,0875; 19 leituras 19 × 140.000 × 0,05 / 1.000.000 = 0,133; saídas 20 × 1.000 × 2,50 / 1.000.000 = 0,05; total **US$ 0,2705**, ignorando os tokens das perguntas. Sem cache seria US$ 1,45. Lição: o cache reduz bastante, mas a divisão em requisições abaixo do degrau ainda pode ser competitiva; compare sempre as duas.

## 3.9 Panorama de empresas e modelos

**Básico.** Entrada: 4 / 0,10 = 40 vezes. Saída: 20 / 0,50 = 40 vezes.

**Intermediário.** DeepSeek-V4-Pro: 49 / 1.600 = 3,06%. Qwen3.8-2.4T-A95B: 95 / 2.400 = 3,96%. O V4-Pro ativa menos por token.

**Desafio.** Modelo de resposta: escolha uma empresa, abra a página oficial de modelos ou o histórico de mudanças e anote nome, ID, data e URL. Por exemplo, o histórico da Mistral registra os modelos Mistral 5 de 17/12/2026 como prévia pública; se você achar algo posterior, registre. Conclusão-modelo: a tabela do capítulo vale no máximo semanas; por isso o método (fonte primária, data, campo "não informado") é o que dura.

## 3.10 Projetos, artefatos e anexos

**Básico.** 8 atas × 3.500 palavras × 1,47 = 41.160 tokens.

**Intermediário.** Instruções-modelo: "Você é um assistente de análise de balanços para um estudante de economia. Use só os documentos do projeto. Para cada número, informe a página. Se a informação não estiver nos documentos, escreva 'não consta nos documentos'. Quando houver comparação entre períodos ou empresas, responda em tabela."

**Desafio.** Resposta-modelo: documentos (ementa, 3 artigos, suas anotações), instruções (papel, formato de citação, "não consta"), perguntas (três típicas da disciplina), cuidados (não subir dados pessoais nem material que a disciplina proíba compartilhar; conferir direitos autorais dos artigos). Estimativa: some palavras × 1,47 e compare com o limite do contexto; o que for grande demais fica de fora ou vira resumo.
