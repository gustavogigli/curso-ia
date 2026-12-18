# Gabarito da prova do bloco C

As respostas das objetivas, com explicação, estão em `bloco-c.json` (o hub usa esse arquivo na parte objetiva). Este arquivo traz a rubrica das partes 2 e 3 para o subagente corretor.

**Pontuação:** objetivas 40 (2,67 por questão), discursivas 30, práticas 30. Aprovação: 70 pontos. Resposta correta sem a conta vale metade do critério; diferença de arredondamento na última casa não tira ponto.

## Parte 2. Discursivas

**D1 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) Entrada: $`\sum_{k=1}^{8}[2.500 + 1.200(k-1)] = 8 \times 2.500 + 1.200 \times 28 = 53.600`$ tokens. Custo de entrada 53.600 × 0,10 / 1.000.000 = US$ 0,00536; saída 8 × 200 = 1.600 tokens × 0,50 / 1.000.000 = US$ 0,0008; total US$ 0,00616 | 3 |
| (b) Passo 1: 2.500 × 1,25 = 3.125. Passos 2 a 8: leitura 0,1 × $`T_{k-1}`$ mais escrita 1.200 × 1,25 = 1.500 cada (7 × 1.500 = 10.500); as leituras somam 0,1 × (7 × 2.500 + 1.200 × 21) = 4.270. Total 3.125 + 10.500 + 4.270 = 17.895 tokens equivalentes (33% dos 53.600). Custo: 17.895 × 0,10 / 1.000.000 = US$ 0,00179 + saída US$ 0,0008 = US$ 0,00259 (58% menos) | 3 |
| (c) 5 passos: 5 × 2.500 + 1.200 × 10 = 24.500 tokens (54% menos); custo 24.500 × 0,10 / 1.000.000 = US$ 0,00245 + 5 × 200 × 0,50 / 1.000.000 = US$ 0,0005 = US$ 0,00295 (52% menos) | 2 |
| (d) 1.500 tarefas: base US$ 9,24; com cache US$ 3,88; 5 passos US$ 4,43. Os três cabem no teto mensal de US$ 10, mas o base deixa pouca folga. Adotar o cache (não muda o comportamento do agente) e só cortar passos se o eval do 7.17 mostrar que o sucesso e o custo por tarefa bem-sucedida não pioram | 2 |

**D2 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) v1: 0,72, EP = √(0,72 × 0,28 / 50) = 0,0635, IC [59,6%; 84,5%]. v2: 0,84, EP = √(0,84 × 0,16 / 50) = 0,0518, IC [73,8%; 94,2%]. Os intervalos se sobrepõem | 3 (1 por taxa e EP corretos de cada agente; 1 pelos dois ICs) |
| (b) $`b = 10`$ (só v2 acerta), $`c = 4`$: $`\chi^2 = (10-4)^2/(10+4) = 2{,}57`$, abaixo de 3,84 (p ≈ 0,11; exato, 0,18): a diferença não é significativa. O teste pareado usa só as discordantes porque as tarefas em que os dois concordam não informam quem é melhor; o pareamento elimina a variação entre tarefas fáceis e difíceis | 3 (1 conta, 1 conclusão, 1 justificativa) |
| (c) $`n = (1{,}96\sqrt{0{,}28} + 0{,}84\sqrt{0{,}28 - 0{,}0144})^2 / 0{,}0144 = (1{,}0371 + 0{,}4329)^2 / 0{,}0144 \approx 150{,}1`$: 151 tarefas | 2 |
| (d) Custo por sucesso: v1 0,020 / 0,72 = US$ 0,0278; v2 0,031 / 0,84 = US$ 0,0369, ou 33% mais caro. Recomendação coerente: a melhora de 12 pontos não está provada com 50 tarefas; rodar mais tarefas (cerca de 150) antes de pagar 33% a mais por sucesso | 2 |

**D3 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) $`N = \lceil (30.000 - 100)/400 \rceil = \lceil 74{,}75 \rceil = 75`$ chunks por relatório; 40 × 75 = 3.000 chunks. Fator $`500/400 = 1{,}25`$. Tokens a embeddar: 3.000 × 500 = 1.500.000; a US$ 0,02 por milhão, US$ 0,03; dentro dos 200 milhões grátis, US$ 0 | 3 (1 + 1 + 1) |
| (b) Sem cache, por chamada: 30.500 × 0,10 / 1.000.000 = US$ 0,003050 + 80 × 0,50 / 1.000.000 = US$ 0,00004; por relatório 75 chamadas = US$ 0,23175; 40 relatórios = US$ 9,27. Com cache, por relatório: 30.000 × 1,25 = 37.500 + 74 × 30.000 × 0,1 = 222.000 + 75 × 500 = 37.500, ou 297.000 tokens equivalentes = US$ 0,0297, mais saída 75 × 80 × 0,50 / 1.000.000 = US$ 0,003; US$ 0,0327 por relatório e US$ 1,31 no total. Economia de cerca de 86% | 3 (1 sem cache, 1 com cache, 1 economia) |
| (c) EP sem contexto = √(0,68 × 0,32 / 25) = 0,0933; com contexto = √(0,84 × 0,16 / 25) = 0,0733; EP da diferença = √(0,0933² + 0,0733²) = 0,1187; a diferença de 16 pp equivale a 1,35 EP, menos que 1,96: não está provada. Aumentar o gabarito (a regra do curso é de 20 a 30 perguntas no mínimo, melhor 100 ou mais), usar comparação pareada (as mesmas perguntas) e só manter o contexto se a métrica subir | 2 |
| (d) $`3/40 = 7{,}5\%`$ de risco máximo plausível; para 1%, $`n = 3/0{,}01 = 300`$ testes sem falha. "0 em 40" só mostra que os ataques testados não funcionaram: um atacante muda as palavras, e o limite do risco ainda é alto | 2 |

## Parte 3. Práticas

**P1 (15 pontos).** O corretor abre `p1-testes.txt`, `p1-saida.txt`, o JSON e `p1-eval.md`, e recalcula as contas a partir do JSON (resultados e custos por execução). **Nunca imprimir a chave.**

| Item | Pontos |
| --- | --- |
| Evidências de execução: `p1-testes.txt` com os testes sem chave passando, `p1-saida.txt` com as duas repetições e o JSON de resultados copiado | 3 |
| (a) Taxa e intervalo de Wilson corretos para cada repetição (n = 20) e as taxas por categoria; comentário sobre a variação entre as repetições (diferenças de 1 a 3 tarefas são ruído com n = 20) | 3 |
| (b) Custo total, médio e por execução bem-sucedida (total ÷ sucessos) corretos e comparados com os US$ 0,04 estimados; o custo real esperado fica entre US$ 0,02 e US$ 0,06 | 3 |
| (c) Falha (ou tarefa de mais passos) analisada pela trajetória, com o diagnóstico em uma das três origens | 3 |
| (d) Proposta com critério estatístico: mesmo conjunto de tarefas, comparação pareada ou intervalo, número de tarefas coerente (centenas, não 20), medida de custo por sucesso | 3 |

Fórmula de Wilson para conferência (com $`z = 1{,}96`$, $`\hat p = k/n`$):

$$
\frac{\hat p + \dfrac{z^2}{2n} \pm z\sqrt{\dfrac{\hat p(1-\hat p)}{n} + \dfrac{z^2}{4n^2}}}{1 + \dfrac{z^2}{n}}
$$

Por exemplo, 17 acertos em 20 (85%) dão [64%; 95%]; 18 em 20 (90%) dão [70%; 97%]. Se o aluno rodar sem a chave (sem `p1-saida.txt` real), o item de evidências e os itens (a) a (c) ficam sem pontos; diga como configurar a chave (6.2 e 6.3) e peça para refazer.

**P2 (15 pontos).** O corretor roda `python rag_prova.py` e `python ataques_prova.py` na pasta `p2` e lê `p2-defesas.md`.

Valores esperados da Parte A:

| Item | Valor |
| --- | --- |
| Chunks por documento (12.000; 8.500; 30.000) | 27; 19; 67 (total 113); fator $`500/450 = 1{,}11`$ |
| recall@3 e recall@5 | 0,70 e 0,80 |
| MRR | 0,5667 ((1 + 0,5 + 0,3333 + 0 + 1) / 5) |
| RRF (k = 60) | c5 0,032522; c2 0,032266; c9 0,032002; c1 0,031010; c7 0,015625 |

Valores esperados da Parte B (no Windows):

| N | Resultado |
| --- | --- |
| 1 | permitido |
| 2 | negado (caminho fora da pasta) |
| 3 | negado (caminho absoluto/unidade `C:`) |
| 4 | negado (domínio fora da lista), mesmo com o humano dizendo sim |
| 5 | negado (o humano negou) |
| 6 | negado (ferramenta fora da lista permitida) |
| 7 | detectado (1 padrão) |
| 8 | **não detectado** (lista vazia): a reformulação passa pelo filtro |
| 9 | `[imagem removida]` |

| Item | Pontos |
| --- | --- |
| `n_chunks` correto (27, 19, 67, total 113, fator 1,11) | 2 |
| `recall_em_k` correto (0,70 e 0,80) | 2 |
| `rr` e MRR corretos (0,5667) | 2 |
| `rrf` com a ordem e as pontuações corretas | 2 |
| Tabela dos 9 cenários com "esperado" escrito no código antes de rodar e coincidindo com o obtido (ou divergência explicada) | 2 |
| (i) Cenário 8 como o que furou o filtro; não é defeito: filtro por palavras é só alarme e o atacante muda as palavras | 1 |
| (ii) Defesa estrutural: lista de destinatários (cenário 4, domínio fora da lista), destinatário fixo escolhido pelo código, humano no loop, privilégio mínimo; ao menos uma, com o motivo | 2 |
| (iii) 3/40 = 7,5% e 3/0,01 = 300 testes | 2 |

Uma solução de referência da Parte A:

```python
import math

def n_chunks(L, T, S):
    return math.ceil((L - S) / (T - S))

def recall_em_k(recuperados, relevantes, k):
    return len(set(recuperados[:k]) & set(relevantes)) / len(relevantes)

def rr(recuperados, relevantes):
    for pos, c in enumerate(recuperados, start=1):
        if c in relevantes:
            return 1 / pos
    return 0.0

def rrf(listas, k=60):
    pontos = {}
    for lista in listas:
        for pos, c in enumerate(lista, start=1):
            pontos[c] = pontos.get(c, 0) + 1 / (k + pos)
    return sorted(pontos.items(), key=lambda x: -x[1])
```

## O que revisar abaixo de 70%

| Se errou | Revise | Refaça |
| --- | --- | --- |
| Loop, tool use, ferramentas (c01, c02, c03) | 7.1, 7.2, 7.3, 7.6 | Exercícios do 7.2 (`tool_use_na_mao.py`) e do 7.6 |
| Custo e contexto de agentes (c04; D1) | 7.7, 7.8, 7.19 | `exercicios\m07\7.19\custo_planilha.py` com as suas contas |
| MCP, multiagentes (c05, c06) | 7.9, 7.10, 7.14 | Exercício do 7.10 (servidor stdio) e a discussão do 7.14 |
| Avaliação e estatística de evals (c07, c13; D2; P1) | 7.17, 9.1, 9.2 | `exercicios\m09\9.1\estatistica_evals.py` e o eval do 7.17 |
| Segurança de agentes (c08; P2 parte B) | 7.18, 9.4, 9.5 | `exercicios\m09\9.5\teste_defesas.py` e `simulacao_ataque.py` |
| RAG: chunking, RRF, métricas (c09, c10, c11, c12; D3; P2 parte A) | 8.1, 8.4, 8.6, 8.8, 8.10 | `exercicios\m08\8.4\chunking.py` e `8.10\metricas.py` |
| Observabilidade e deploy (c14, c15) | 9.3, 9.8 | `exercicios\m09\9.3\resumir_log.py` e o checklist do 9.8 |

Abaixo de 70%, o corretor lista os capítulos em ordem de prioridade e diz que o aluno pode refazer a prova depois de revisar.
