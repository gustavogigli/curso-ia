# Prova final cumulativa

Todo o curso: módulos 0 a 14, blocos A (terminal e Git), B (modelos, prompts e API), C (agentes, RAG e produção), D (Python, machine learning e deep learning) e E (tópicos avançados e carreira).

| Parte | Formato | Pontos | Tempo sugerido |
| --- | --- | --- | --- |
| 1. Objetivas | 40 questões no modo prova do site | 40 | 80 min |
| 2. Discursivas | 5 questões, respostas num arquivo | 30 | 50 min |
| 3. Projeto | 1 projeto curto no seu computador | 30 | 50 min |
| Total | | 100 | 3 h |

**Aprovação: 70 pontos.** Sem consulta à apostila durante a prova. Pode usar calculadora, planilha, `python -c`, o `Get-Help` do PowerShell, o `help()` do Python e a ajuda dos próprios scripts (`--help`), como usaria no trabalho. Mostre as contas: resposta sem conta vale metade.

O gabarito fica em `provas/gabaritos/`. Código de honra: abra só depois de entregar.

**Preços usados na prova (Haiku 5.5):** US$ 0,10 por milhão de tokens de entrada (até 100 mil tokens por prompt) e US$ 0,50 por milhão de saída. Sonnet 5.5: US$ 2 por milhão de entrada e US$ 10 de saída. Leitura de cache: 0,1 do preço de entrada. Escrita de cache: 1,25 do preço de entrada. Batch: 50% de desconto. Tokens de raciocínio são cobrados como saída.

**Custo de API da prova: abaixo de US$ 0,30.** Só o projeto da parte 3 usa API; a conta está na própria tarefa.

## Como entregar

1. Crie a pasta `C:\Users\<você>\cursos\provas\final`.
2. Faça a parte 1 no site: menu **Modo prova** → **Prova final cumulativa**. Anote a nota e as questões que errou num arquivo `objetivas.txt` dentro da pasta.
3. Escreva as respostas da parte 2 em `discursivas.md`, na mesma pasta, com as contas.
4. Faça o projeto da parte 3 na subpasta `projeto`. Nunca coloque a chave da API em nenhum arquivo da entrega e confira o `.gitignore` antes do primeiro commit.
5. No Claude Code, dentro da pasta do curso, peça: `use o subagente corretor para corrigir a minha prova final, que está em C:\Users\<você>\cursos\provas\final`.

## Parte 1. Objetivas (40 pontos)

As 40 questões estão no modo prova do site, com cronômetro de 80 minutos. Cada questão vale 1 ponto. Elas cobrem os cinco blocos na proporção das horas do curso.

## Parte 2. Discursivas (30 pontos, 6 cada)

Responda com as contas e uma conclusão de 2 a 3 linhas em cada questão.

**D1. (Conversa com memória e escolha de modelo, capítulos 3.7, 6.5 e 6.11)** Um tutor de macroeconomia no Haiku 5.5 conversa em $`N = 20`$ turnos. O prompt de sistema tem $`s = 500`$ tokens, cada pergunta $`u = 80`$, cada resposta devolvida ao histórico $`r = 220`$, e a saída faturada por turno é de 250 tokens (os 30 a mais são raciocínio que não volta ao histórico). A API não guarda a conversa: o turno $`t`$ envia o sistema, as $`t`$ perguntas e as $`t - 1`$ respostas, ou seja,

$$
E_{\text{total}} = N\,s + u\,\frac{N(N+1)}{2} + r\,\frac{N(N-1)}{2}
$$

- (a) Quantos tokens de entrada a conversa consome? Quantos consumiria se cada pergunta fosse isolada (sem memória)? Qual é a razão? (2 pontos)
- (b) Custo total da conversa (entrada mais saída). (1,5 ponto)
- (c) Com $`N = 100`$ turnos, qual é a entrada total e quantas vezes ela cresce em relação a $`N = 20`$, tendo o número de turnos crescido 5 vezes? (1 ponto)
- (d) Custo da mesma conversa de 20 turnos no Sonnet 5.5 e a razão em relação ao Haiku. (1,5 ponto)

**D2. (Avaliar um RAG, capítulos 8.10, 9.1 e 9.2)** Você compara a busca sem reranking e com reranking num gabarito de 100 perguntas. O recall@5 foi 72 sem reranking e 81 com reranking (acertos em 100). Nas mesmas perguntas: os dois acertaram em 67; só o reranking acertou em 14; só a busca sem reranking acertou em 5; os dois erraram em 14.

- (a) Para cada versão, calcule a taxa, o erro padrão $`\sqrt{\hat p(1-\hat p)/n}`$ e o intervalo de Wald de 95% ($`\hat p \pm 1{,}96\,EP`$). Os intervalos se sobrepõem? (1,5 ponto)
- (b) Faça o teste de McNemar, $`\chi^2 = (b - c)^2/(b + c)`$ (valor crítico de 5% com 1 grau de liberdade: 3,84). A diferença é significativa? Por que a conclusão pode diferir da sobreposição dos intervalos? (1,5 ponto)
- (c) Um juiz LLM classificou 78% das respostas do sistema como corretas. Numa calibração com humanos, o juiz tem sensibilidade $`S_e = 0{,}90`$ e especificidade $`S_p = 0{,}85`$. Corrija a taxa pela fórmula de Rogan-Gladen, $`\hat p = (p_J + S_p - 1)/(S_e + S_p - 1)`$. (2 pontos)
- (d) O reranking com o Haiku 5.5 custa cerca de US$ 0,0007 por pergunta. Quanto custa por mês com 5.000 perguntas, e qual é a sua recomendação? (1 ponto)

**D3. (Classificação de crédito, capítulos 11.6 e 11.7)** Um modelo de inadimplência testado em 1.000 clientes (100 inadimplentes) deu: 60 verdadeiros positivos, 40 falsos negativos, 90 falsos positivos e 810 verdadeiros negativos ("positivo" = inadimplente). Um falso negativo (conceder crédito a quem não paga) custa R$ 8.000; um falso positivo (negar a um bom pagador) custa R$ 500.

- (a) Calcule precisão, recall, F1 e acurácia. (2 pontos)
- (b) Qual é a acurácia de "aprovar todo mundo" e por que ela engana? (1 ponto)
- (c) Custo total dos erros do modelo e de "aprovar todo mundo". (1,5 ponto)
- (d) Mostre que o limiar que minimiza o custo esperado é prever inadimplência quando $`\hat p > c_{FP}/(c_{FP} + c_{FN})`$ e calcule-o. Por que o 0,5 não é o limiar certo aqui? (1,5 ponto)

**D4. (Um neurônio, de ponta a ponta, capítulos 11.6, 12.2, 12.3 e 12.4)** Um neurônio com sigmoide tem entrada $`\mathbf{x} = (1;\ 2)`$, pesos $`\mathbf{w} = (0{,}5;\ -0{,}25)`$, viés $`b = 0{,}1`$ e alvo $`y = 1`$. A perda é a entropia cruzada, $`-\ln\hat p`$ para $`y = 1`$, e a taxa de aprendizado é $`\eta = 0{,}5`$.

- (a) Calcule $`z = \mathbf{w}\cdot\mathbf{x} + b`$ e $`\hat p = \sigma(z)`$. (1 ponto)
- (b) Calcule a perda. (1 ponto)
- (c) Calcule $`\partial L/\partial z`$, $`\partial L/\partial \mathbf{w}`$ e $`\partial L/\partial b`$ (para sigmoide mais entropia cruzada, $`\partial L/\partial z = \hat p - y`$). (2 pontos)
- (d) Faça um passo do gradiente descendente e calcule a nova perda. (1,5 ponto)
- (e) Que modelo de econometria esse neurônio é? (0,5 ponto)

**D5. (A escada prompt, cache, RAG e fine-tuning, capítulos 6.9, 8.4, 13.1 e 14.5)** Uma base de 40.000 tokens (resumos de atas) recebe 6.000 perguntas por mês. Cada pergunta tem 120 tokens e cada resposta, 350 tokens de saída, no Haiku 5.5.

- (a) Custo mensal pondo a base inteira em cada chamada, sem cache. (1 ponto)
- (b) Custo mensal com cache da base (leitura a 0,1 do preço de entrada; ignore as escritas) e uma frase dizendo quando essa simplificação deixa de valer. (1,5 ponto)
- (c) Custo mensal com RAG: 5 trechos de 400 tokens mais a pergunta. (1 ponto)
- (d) Um fine-tuning (custo único de US$ 30) encurtaria um prompt de instruções de 1.200 para 100 tokens. Em quantas chamadas se paga e em quantos meses? (1,5 ponto)
- (e) Qual é a sua recomendação e o que mediria antes de decidir? (1 ponto)

## Parte 3. Projeto (30 pontos)

**Um mini-agente de dados do Banco Central, avaliado e com o custo medido (capítulos 2.3, 2.4, 6.2, 6.3, 6.11, 7.3, 7.17, 7.18, 9.1, 9.5 e 14.4).** Na pasta `provas\final\projeto`, entregue um repositório Git com um agente que responde a perguntas sobre séries do Banco Central, um eval de 10 casos com intervalo de confiança e o custo medido.

**1. Preparação (antes de qualquer código).** `git init`, um `.gitignore` com `.env`, `.venv/` e `resultados/`, o ambiente virtual e a chave em variável de ambiente (nunca em arquivo da entrega). Faça no mínimo 4 commits, em Conventional Commits.

**2. A ferramenta `serie_bcb(codigo, data_inicial, data_final)`.** Consulta `https://api.bcb.gov.br/dados/serie/bcdata.sgs.<código>/dados?formato=json&dataInicial=dd/mm/aaaa&dataFinal=dd/mm/aaaa`. Regras: só os códigos **432** (meta da Selic) e **433** (IPCA mensal) são permitidos (o código nega os demais com uma mensagem útil, sem chamar a rede); converta `valor` (texto) para número; no máximo 400 pontos por consulta; devolva linhas compactas `dd/mm/aaaa: valor`; período sem dados devolve a mensagem "sem dados no período". Uma segunda ferramenta, `calculadora`, é opcional (pode usar a do 7.3).

**3. O agente.** Haiku 5.5, loop de ferramentas com **teto de 6 passos**, prompt de sistema curto: papel, uso das ferramentas, "se a ferramenta negar ou não houver dados, diga que não é possível" e "termine com uma linha `RESPOSTA: <número>`". Registre o `usage` de cada chamada e calcule o custo em dólares com os preços acima. Pode partir do `exercicios\m07\7.3\agente.py`, desde que você leia e adapte (a lista de códigos permitidos é nova).

**4. O eval.** Use `provas\material\final\casos.jsonl` (10 casos: `pergunta`, `serie`, `data_inicial`, `data_final`, `operacao` e `tolerancia`). Escreva `avaliar.py` com um **verificador independente do agente**: para cada caso, o código baixa a série por conta própria e calcula o `esperado` pela `operacao` (`acumulado_composto` em %, `maximo`, `minimo`, `media`, `ultimo`, `diferenca_ultimo_primeiro` e `contar_acima` com o `limite`); o caso é certo se $`|\text{resposta} - \text{esperado}| \le \text{tolerância}`$. Nos casos de operação `recusa`, o acerto é: a ferramenta negou a chamada (ou devolveu "sem dados") **e** a resposta final não tem a linha `RESPOSTA:` com um número. Rode **2 repetições** (20 execuções), com um teto de gasto no código de US$ 0,15, e salve `resultados\AAAA-MM-DD_HHMMSS.json` com a pergunta, o esperado, a resposta, os passos, as ferramentas chamadas, os tokens e o custo de cada execução.

**5. Conta de custo antes de rodar.** Escreva no topo de `avaliar.py`: no pior caso, 20 execuções × 30.000 tokens de entrada × US$ 0,10 / 10⁶ = US$ 0,06 de entrada, mais 20 × 6 passos × 300 tokens × US$ 0,50 / 10⁶ = US$ 0,018 de saída, ou US$ 0,078 no total. O custo esperado é cerca de US$ 0,02 a US$ 0,04. O limite desta tarefa é US$ 0,30.

**6. O relatório (`relatorio.md`).** (a) A arquitetura e a decisão: por que um agente e não um workflow de roteamento? (b) A taxa de sucesso de **cada repetição** (n = 10) com o intervalo de Wilson de 95%, e por categoria (série 433, série 432, recusas). (c) O custo medido: total, médio por execução, por execução bem-sucedida, passos médios; a estimativa contra o real; a projeção mensal para 3.000 consultas. (d) Uma falha (ou, se nada falhou, o caso de mais passos) analisada pela trajetória: ferramenta, planejamento do agente ou verificador. (e) Segurança e limites: a lista de códigos, o teto de passos, o limite de pontos e o que ainda poderia dar errado. (f) Uma melhoria e quantos casos você precisaria para provar um ganho de 10 pontos percentuais com taxa de discordância de 0,20, pela fórmula pareada $`n = (1{,}96\sqrt{\pi_d} + 0{,}84\sqrt{\pi_d - \delta^2})^2/\delta^2`$.

**7. O `README.md` de portfólio**, com no máximo 15 linhas: o que é, como rodar, o resultado **medido** com o intervalo e o aviso de limites.
