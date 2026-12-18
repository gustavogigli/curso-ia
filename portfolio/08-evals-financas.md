# Projeto 8. Bateria de evals comparando modelos numa tarefa de finanças

**Liberado após:** módulo 9 (capítulos 9.1, 9.2, 9.3 e 9.7). **Tempo:** 8 a 12 horas. **Custo:** cerca de US$ 2,60 para a bateria inteira, com a Batch API (limite do projeto: US$ 3).

## O que você vai construir

Um repositório que responde, com estatística, à pergunta "qual modelo vale o preço nesta tarefa de finanças?". A tarefa: ler trechos de comunicados do Copom e devolver a **decisão** (`alta`, `manutencao` ou `corte`) e a **nova Selic** em número. Você monta um conjunto de 600 casos com rótulos conferidos, roda o Haiku 5.5, o Sonnet 5.5 e o Opus 5.5 pela Batch API, corrige com código, compara os modelos em pares (McNemar) com intervalos de confiança e fecha com uma recomendação de custo por acerto.

## O que isto mostra a um recrutador

- Que você mede qualidade de sistemas de IA em vez de confiar na impressão: taxa de acerto com intervalo de Wilson, comparação pareada, tamanho de amostra calculado.
- Que você conhece o custo real de cada decisão (conta por modelo, desconto de 50% do lote, custo por acerto).
- Que você separa desenvolvimento de teste retido e escreve o critério de sucesso **antes** de ver o resultado.
- Que você trata a conta de API e o log como parte do produto (9.3 e 9.7).

## Custo estimado, com a conta

Cada caso: cerca de 400 tokens de entrada (instruções e trecho) e 200 de saída (inclui o raciocínio com `effort` baixo). Preços em lote (50% do normal, 18/12/2026, por milhão de tokens):

| Modelo | Entrada | Saída | Por caso | 600 casos |
| --- | --- | --- | --- | --- |
| Haiku 5.5 | US$ 0,05 | US$ 0,25 | $`(400 \times 0{,}05 + 200 \times 0{,}25)/10^6 = 0{,}000070`$ | US$ 0,042 |
| Sonnet 5.5 | US$ 1 | US$ 5 | $`(400 \times 1 + 200 \times 5)/10^6 = 0{,}0014`$ | US$ 0,84 |
| Opus 5.5 | US$ 2 | US$ 10 | $`(400 \times 2 + 200 \times 10)/10^6 = 0{,}0028`$ | US$ 1,68 |

Total: $`0{,}042 + 0{,}84 + 1{,}68 \approx`$ **US$ 2,56**. Sem o lote, seria o dobro (US$ 5,12): por isso o lote é obrigatório neste projeto. Teste o código com 20 casos no Haiku antes (cerca de US$ 0,0014 em lote). **Não repita** o Opus sem necessidade: uma repetição extra custa US$ 1,68 e estoura o limite de US$ 3.

**Quantos casos?** Para detectar 5 pontos de diferença entre dois modelos com 12% de discordância, o capítulo 9.1 pede cerca de 375 perguntas (5% de nível, 80% de poder). Com 600, você fica folgado e ainda reserva um grupo retido.

## Funcionalidades (do mínimo ao desejável)

| Nível | Funcionalidade | Capítulo de apoio |
| --- | --- | --- |
| Mínimo | `casos.jsonl` com 600 casos e rótulos (decisão e Selic nova), versionado no Git | 9.2 |
| Mínimo | Critério de sucesso escrito no README **antes** da primeira rodada | 9.1 |
| Mínimo | Rodar os 3 modelos pela Batch API e gravar `resultados_<modelo>.jsonl` | 6.10, 9.7 |
| Mínimo | Acerto por modelo com intervalo de Wilson | 9.1 |
| Bom | Comparação pareada (McNemar exato e IC da diferença) para cada par de modelos | 9.1 |
| Bom | Separar 200 casos de desenvolvimento e 400 de teste retido; abrir o teste uma vez | 9.1 |
| Bom | Linha de base de palavras-chave, para saber se o modelo vale o custo | 9.2 |
| Bom | Tabela de custo por acerto e uma recomendação (qual modelo, e quando subir) | 9.7 |
| Desejável | Análise dos erros por categoria (negação, número de reunião anterior) | 9.2 |
| Desejável | Juiz LLM calibrado (kappa, sensibilidade, especificidade) para uma segunda tarefa de resumo | 9.2 |
| Desejável | Log JSON Lines de custo e latência | 9.3 |

## Passo a passo

1. Crie o repositório público `evals-financas` e clone em `~\cursos` (capítulo 2.5). Crie o ambiente (`py -3.14 -m venv .venv`, `pip install anthropic`) e o `.gitignore` com `.venv/`, `.env`, `__pycache__/` e `lotes/` antes do primeiro commit.
2. Escreva o `README.md` com a **pergunta** e o **critério de sucesso** (exemplo: "acerto de pelo menos 92% no teste retido, com limite inferior de Wilson acima de 88%; só subo de modelo se o ganho for estatisticamente distinto de zero e o custo por acerto couber no orçamento"). Faça o commit antes de rodar qualquer modelo.
3. Monte os 600 casos. Fontes: comunicados e atas públicos do Banco Central (copie trechos, guarde a origem e a data de cada um), mais casos de borda que você escreve (negação, "debateram elevar, mas mantiveram", referência à reunião anterior). Rótulo e Selic nova conferidos **à mão** em cada caso. Evite contaminação: prefira reuniões recentes e casos que você mesmo escreveu. Formato por linha: `{"id": 1, "texto": "...", "decisao": "manutencao", "selic": 14.25, "grupo": "teste"}`.
4. Escreva `corretor.py` (acerto exato normalizado para a decisão; tolerância de 0,001 para a Selic). Teste-o com 5 casos à mão, sem API.
5. Escreva `linha_de_base.py` (palavras-chave) e rode: é o piso (capítulo 9.2).
6. Escreva `lote.py`: monta um pedido por caso (`custom_id` igual ao `id`, saída estruturada com `decisao` e `selic`), cria o lote de cada modelo (capítulo 6.10) e guarda o id do lote. Antes de enviar os 600, envie 20 casos e confira o custo no Console (**Usage**).
7. Quando os lotes terminarem (até 24 horas; costuma ser bem menos), baixe os resultados e grave `resultados_<modelo>.jsonl` (acerto 0 ou 1 por caso, tokens e custo calculado).
8. Escreva `analise.py` com as funções do capítulo 9.1 (`ic_wilson`, `mcnemar`, diferença pareada): imprima uma tabela com acerto e IC por modelo, os 3 pares comparados e o custo por acerto $`\text{custo total}/\text{acertos}`$.
9. Abra o grupo de **teste retido uma vez** para a tabela final. Reporte também os erros: leia cada um e classifique (erro do modelo ou rótulo discutível).
10. Escreva a seção de conclusão: qual modelo você recomendaria, por quê, e a conta. Inclua uma frase honesta sobre o que o experimento **não** prova (uma tarefa, 600 casos, lista de comunicados fixa).

## Estrutura do repositório

```text
evals-financas/
  casos.jsonl            # 600 casos com rótulo e grupo (desenvolvimento ou teste)
  corretor.py            # acerto exato normalizado e tolerância da Selic
  linha_de_base.py       # classificador de palavras-chave
  lote.py                # monta e envia os lotes; baixa os resultados
  analise.py             # Wilson, McNemar, custo por acerto
  resultados/            # um .jsonl por modelo
  requirements.txt       # anthropic==2.22.0
  .env.example           # nomes das variáveis, valores falsos
  .gitignore
  README.md
  LICENSE
```

## README modelo

```markdown
# Evals em finanças: qual modelo vale o preço?

Comparação de Claude Haiku 5.5, Sonnet 5.5 e Opus 5.5 na leitura de comunicados do Copom.

## O problema
Quero saber se um modelo maior melhora a leitura de decisões do Copom o suficiente para
justificar o custo. Critério definido antes dos testes: (copie do passo 2).

## Como funciona
1. 600 casos rotulados à mão (200 desenvolvimento, 400 teste retido).
2. Cada modelo roda pela Batch API (50% de desconto).
3. Acerto exato da decisão e da Selic, com intervalo de Wilson.
4. Comparação pareada (McNemar) e custo por acerto.
Tecnologias: Python 3.14, SDK `anthropic`.

## Resultados
(tabela: modelo, acerto, IC95%, custo, custo por acerto; e a matriz de discordâncias de cada par)

## Como rodar
(clonar, venv, pip install -r requirements.txt, ANTHROPIC_API_KEY pela tela de variáveis,
 python lote.py, python analise.py)
Custo estimado: cerca de US$ 2,60.

## O que aprendi
(3 a 5 linhas: o que os intervalos mostraram, o erro mais frequente, o que mudaria com mais casos)
```

## Critérios de pronto

- [ ] O critério de sucesso está no README e foi comitado **antes** dos resultados (confira o histórico do Git).
- [ ] Os 600 casos têm origem registrada e rótulo conferido; nenhum dado pessoal (capítulo 9.6).
- [ ] O teste retido foi aberto uma única vez.
- [ ] Todo acerto vem com intervalo de Wilson, e toda comparação de modelos é pareada, com valor-p exato.
- [ ] A tabela de custo mostra a conta com o desconto do lote e o total fica abaixo de US$ 3, conferido na página **Usage**.
- [ ] Há uma linha de base sem IA e a análise dos erros.
- [ ] Nenhuma chave no repositório (`git log -p | Select-String "sk-ant"` não mostra nada).
- [ ] Um desconhecido consegue rodar `analise.py` com os resultados já incluídos, sem chave.
- [ ] README com as quatro partes do [padrão](README.md#o-readme-de-todo-projeto).

## Para ir além

- [Anthropic: definir critérios de sucesso e criar avaliações](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Anthropic: preços e Batch API](https://platform.claude.com/docs/en/about-claude/pricing)
- [Wikipedia: teste de McNemar](https://en.wikipedia.org/wiki/McNemar%27s_test)
