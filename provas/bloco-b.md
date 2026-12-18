# Prova do bloco B: Entendendo a IA

Módulos 3 (Como um LLM funciona), 4 (Programar com IA), 5 (Prompt engineering) e 6 (APIs de modelos).

| Parte | Formato | Pontos | Tempo sugerido |
| --- | --- | --- | --- |
| 1. Objetivas | 15 questões no modo prova do site | 40 | 30 min |
| 2. Discursivas | 3 questões, respostas num arquivo | 30 | 30 min |
| 3. Práticas | 2 tarefas no seu computador | 30 | 30 min |
| Total | | 100 | 90 min |

**Aprovação: 70 pontos.** Sem consulta à apostila durante a prova. Pode usar calculadora, planilha, o `Get-Help` do PowerShell e o `git help`, como usaria no trabalho. Mostre as contas: resposta sem conta vale metade.

O gabarito fica em `provas/gabaritos/`. Código de honra: abra só depois de entregar.

**Preços usados na prova (Haiku 5.5):** US$ 0,10 por milhão de tokens de entrada e US$ 0,50 por milhão de saída. Leitura de cache: 0,1 do preço de entrada. Escrita de cache: 1,25 do preço de entrada. Batch API: 50% de desconto. Sonnet 5.5: US$ 2 e US$ 10. Opus 5.5: US$ 4 e US$ 20.

## Como entregar

1. Crie a pasta `C:\Users\<você>\cursos\provas\bloco-b`.
2. Faça a parte 1 no site: menu **Modo prova** → **Prova do bloco B**. Anote a nota e as questões que errou num arquivo `objetivas.txt` dentro da pasta.
3. Escreva as respostas da parte 2 em `discursivas.md`, na mesma pasta. Cada questão com as contas.
4. Faça a parte 3 seguindo as instruções de cada tarefa (subpastas `p1` e `p2`).
5. No Claude Code, dentro da pasta do curso, peça: `use o subagente corretor para corrigir a minha prova do bloco B, que está em C:\Users\<você>\cursos\provas\bloco-b`.

## Parte 1. Objetivas (40 pontos)

As 15 questões estão no modo prova do site, com cronômetro de 30 minutos. Cada questão vale 40 ÷ 15 ≈ 2,67 pontos.

## Parte 2. Discursivas (30 pontos, 10 cada)

Responda com as contas e uma conclusão de 2 a 4 linhas em cada questão.

**D1. (Custo de uma conversa, capítulos 3.3, 3.8, 6.5 e 6.9)** Um chatbot de atendimento de uma corretora usa o Haiku 5.5. O prompt de sistema tem 2.000 tokens. Em cada turno, a pergunta do cliente tem 150 tokens e a resposta tem 450. A API não guarda estado: o histórico inteiro é reenviado a cada turno. Uma conversa tem 20 turnos.

- (a) Quantos tokens de entrada o turno 20 envia? Quantos tokens de entrada e de saída a conversa inteira consome? (3 pontos)
- (b) Quanto custa uma conversa no Haiku 5.5? E 1.000 conversas por mês, comparadas com a sua meta de US$ 10 por mês? Quantas vezes mais caro seria o Sonnet 5.5? (3 pontos)
- (c) Se você marcar o prompt de sistema (2.000 tokens) com `cache_control` e todos os turnos caírem dentro de 5 minutos, quantos tokens equivalentes a entrada passa a custar e qual é o novo custo de uma conversa? (2 pontos)
- (d) Se o histórico enviado for limitado às 5 últimas trocas (pergunta mais resposta), quantos tokens de entrada a conversa consome? Cite um risco dessa estratégia. (2 pontos)

**D2. (Temperatura e alucinação, capítulos 3.4 e 3.6)** Depois de "O Copom decidiu", o modelo atribui aos três próximos tokens os logits z = (3, 1, 0), para "manter", "elevar" e "reduzir".

- (a) Calcule as probabilidades do softmax, $`p_i = e^{z_i/T} / \sum_j e^{z_j/T}`$, para T = 1, T = 0,5 e T = 2. Arredonde em 4 casas. (3 pontos)
- (b) Explique em duas frases o que a temperatura baixa e a alta fazem com a distribuição. (1 ponto)
- (c) Explique por que `temperature=0` nunca garantiu saída idêntica e qual é o estado atual da API no Sonnet 5.5. (2 pontos)
- (d) Um agente extrai 12 números de um release. Se cada número tem 97% de chance de estar certo, de forma independente, qual a chance de os 12 estarem todos certos? (2 pontos)
- (e) Qual deveria ser o acerto individual mínimo $`q`$ para a chance de os 12 estarem certos chegar a 90%? Use $`P = q^{n}`$. (2 pontos)

**D3. (Testar prompts, capítulos 5.9, 6.10 e 6.11)** Você testou duas versões de um prompt de classificação nos mesmos 40 casos: a v1 acertou 30 e a v2 acertou 34.

- (a) Calcule as taxas de acerto e o erro padrão de cada uma, $`EP = \sqrt{p(1-p)/n}`$. (2 pontos)
- (b) Monte o intervalo aproximado de 95% de cada uma ($`p \pm 1{,}96\,EP`$) e o erro padrão da diferença, $`\sqrt{EP_1^2 + EP_2^2}`$. Dá para afirmar que a v2 é melhor? (3 pontos)
- (c) Quantos casos você precisaria para estimar a taxa da v2 (supondo 85%) com margem de ±5 pontos percentuais, usando $`n = z^2 p(1-p)/m^2`$ com $`z = 1{,}96`$? (2 pontos)
- (d) Cada chamada tem 1.200 tokens de entrada e 150 de saída no Haiku 5.5. Quanto custa rodar as duas versões nos casos da conta (c), e quanto custaria pela Batch API? (3 pontos)

## Parte 3. Práticas (30 pontos, 15 cada)

**P1. Revisar código escrito por IA (capítulos 4.2, 4.11 e 2.x).** O arquivo `exercicios\m04\rendimento.py` foi "escrito por uma IA, sem revisão humana" e tem bugs. O arquivo `exercicios\m04\testar_rendimento.py` tem os testes com valores calculados à mão. Na pasta `provas\bloco-b\p1`:

1. Copie os dois arquivos para a pasta, rode `git init` e faça o primeiro commit (`chore: código gerado por IA, sem revisão`).
2. Rode `py testar_rendimento.py` e salve a saída em `p1-testes-antes.txt`.
3. Corrija os bugs, **um commit por bug**, com mensagens no padrão Conventional Commits. Você pode usar o Claude Code, mas leia o diff antes de aceitar.
4. Rode os testes de novo e salve a saída em `p1-testes-depois.txt`. Todos devem passar.
5. Adicione ao `testar_rendimento.py` um caso novo, com um valor que **você** calculou à mão (diga a conta num comentário). Depois quebre de propósito a função correspondente, mostre que o teste falha (salve a saída em `p1-teste-falha.txt`) e desfaça a quebra.
6. Em `p1-revisao.md`, para cada bug: o que estava errado, que número errado sairia numa análise real (dê um exemplo em reais ou pontos percentuais) e a qual dos cinco riscos do capítulo 4.11 ele pertence.

**P2. Dois prompts, um custo, uma conclusão honesta (capítulos 5.3, 5.9, 6.4, 6.11).** Use o ambiente do capítulo 6.4 (`~\cursos\api-claude`, com `anthropic` instalado e a variável `ANTHROPIC_API_KEY`). Na pasta `provas\bloco-b\p2`:

1. Copie para lá o arquivo `provas\material\bloco-b\trechos-release.csv` (16 trechos fictícios de releases, com a coluna `esperado`: `positivo`, `neutro` ou `negativo`, segundo a reação provável de um investidor).
2. Escreva `classificar.py`: para cada trecho, o Haiku 5.5 classifica com **dois prompts**, a **v1** (instrução curta, só em palavras) e a **v2** (a mesma instrução mais 3 exemplos dentro de `<examples>`; invente os exemplos, **sem** usar os 16 trechos). Cada combinação roda **2 vezes**: 16 × 2 × 2 = 64 chamadas. Use `max_tokens=1024`, não envie `temperature` e não coloque a chave no código.
3. Antes de rodar, estime o custo com `python exercicios\m06\6.11\calculadora_custo.py --tokens 700 --saida 1024 --chamadas 64 --offline` e anote o valor. **Teto desta tarefa: US$ 0,10.** O pior caso, com 700 tokens de entrada e a saída no limite de 1.024, custa cerca de US$ 0,04 (conta no gabarito); programe o script para parar se o custo acumulado passar de US$ 0,10.
4. O script grava `resultados.csv` com uma linha por chamada (id, prompt, repetição, resposta, certo, tokens de entrada, tokens de saída, custo calculado a partir de `usage`), confere `stop_reason` e imprime, por prompt, o acerto, o erro padrão e o custo total.
5. Em `p2-analise.md` (6 a 10 linhas): qual prompt foi melhor, se a diferença supera o ruído (use o erro padrão; lembre que as 2 repetições do mesmo trecho não são amostras independentes), custo real contra o estimado e um trecho que errou, com sua hipótese do porquê.
