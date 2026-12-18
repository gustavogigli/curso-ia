# Gabarito da prova do bloco B

As respostas das objetivas, com explicação, estão em `bloco-b.json` (o hub usa esse arquivo na parte objetiva). Este arquivo traz a rubrica das partes 2 e 3 para o subagente corretor.

**Pontuação:** objetivas 40 (2,67 por questão), discursivas 30, práticas 30. Aprovação: 70 pontos. Regra geral das discursivas: resposta correta sem a conta vale metade do critério; erro de arredondamento pequeno (última casa) não tira ponto.

## Parte 2. Discursivas

**D1 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) Turno 20: 2.000 + 150 + 600 × 19 = 13.550 tokens. Total de entrada: $`\sum_{k=1}^{20}[2.150 + 600(k-1)] = 20 \times 2.150 + 600 \times 190 = 157.000`$. Saída: 20 × 450 = 9.000 | 3 (1 cada) |
| (b) Entrada: 157.000 × 0,10 / 1.000.000 = US$ 0,0157; saída: 9.000 × 0,50 / 1.000.000 = US$ 0,0045; total US$ 0,0202 por conversa; 1.000 conversas = US$ 20,20, o dobro da meta de US$ 10. Sonnet 5.5: 20 vezes (entrada 2 contra 0,10; saída 10 contra 0,50), US$ 0,404 por conversa | 3 (1 por item) |
| (c) Sem cache o sistema custa 20 × 2.000 = 40.000 tokens; com cache: 2.000 × 1,25 + 19 × 2.000 × 0,1 = 2.500 + 3.800 = 6.300. Economia de 33.700 tokens = US$ 0,00337; novo custo ≈ US$ 0,0168 (US$ 16,83 por mil conversas). Só o sistema fica em cache: o histórico continua a preço cheio | 2 |
| (d) Turnos 1 a 6: 2.150, 2.750, 3.350, 3.950, 4.550, 5.150 (soma 21.900); turnos 7 a 20 (14 turnos) com 5.150 cada = 72.100; total 94.000 (cerca de 40% menos). Risco: o modelo esquece o que passou da janela (o cliente deu um dado no turno 2); mitigação: resumo ou dados fixos no sistema | 2 |

**D2 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) T = 1: (0,8438; 0,1142; 0,0420). T = 0,5: (0,9796; 0,0179; 0,0024). T = 2: (0,6285; 0,2312; 0,1402). 1 ponto por linha correta | 3 |
| (b) T baixa concentra a probabilidade no token mais provável; T alta achata a distribuição e dá mais chance aos improváveis | 1 |
| (c) Mesmo com T = 0 nunca houve garantia de saída idêntica entre chamadas (compare por critério, não por texto); no Sonnet 5.5, `temperature`, `top_p` e `top_k` retornam erro 400 (no Haiku 5.5 e no Opus 5.5 omite-se); controle de estilo e estabilidade vem de prompt, formato fixo e `effort` | 2 |
| (d) $`P = 0{,}97^{12} \approx 0{,}694`$: 69,4% | 2 |
| (e) $`q = 0{,}9^{1/12} = e^{\ln 0{,}9 / 12} = e^{-0{,}008780} \approx 0{,}9913`$: 99,13% | 2 |

**D3 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) v1: 0,75, EP = √(0,75 × 0,25 / 40) = 0,0685 (6,8 pp). v2: 0,85, EP = √(0,85 × 0,15 / 40) = 0,0565 (5,6 pp) | 2 |
| (b) IC v1: 0,75 ± 1,96 × 0,0685 = [61,6%; 88,4%]. IC v2: 0,85 ± 1,96 × 0,0565 = [73,9%; 96,1%]. EP da diferença = √(0,0685² + 0,0565²) = 0,0887; a diferença de 10 pp equivale a 1,13 erro padrão, abaixo de 1,96: não dá para afirmar que a v2 é melhor; os intervalos se sobrepõem muito | 3 (1 + 1 + 1 conclusão) |
| (c) $`n = 1{,}96^2 \times 0{,}85 \times 0{,}15 / 0{,}05^2 = 195{,}9`$, ou seja, 196 casos | 2 |
| (d) Por chamada: 1.200 × 0,10 / 1.000.000 = US$ 0,00012 de entrada + 150 × 0,50 / 1.000.000 = US$ 0,000075 de saída = US$ 0,000195. 196 × 2 = 392 chamadas: US$ 0,0764; em lote, US$ 0,0382 | 3 (1 por chamada, 1 total, 1 lote) |

Observação útil, sem pontos extras: a conta (c) dá a margem de uma só taxa; para detectar uma diferença de 10 pp entre dois prompts seriam necessários ainda mais casos.

## Parte 3. Práticas

**P1 (15 pontos).** O corretor roda `git log --oneline` na pasta `p1`, abre os arquivos de saída e roda `py testar_rendimento.py`.

| Item | Pontos |
| --- | --- |
| Repositório com o commit inicial dos dois arquivos originais | 1 |
| `p1-testes-antes.txt` mostra 1 de 4 testes passando (3 falhas) | 1 |
| Três commits de correção, um por bug, em Conventional Commits (por exemplo `fix: acumular taxas por composição`) | 3 |
| `p1-testes-depois.txt` mostra 4 de 4 | 2 |
| `p1-revisao.md`: os 3 bugs explicados, cada um com o número errado que sairia e o risco do 4.11 (1 ponto por bug; 1 ponto pela categoria correta, que é lógica silenciosa nos três) | 4 |
| Teste novo com valor calculado à mão e a conta no comentário | 2 |
| Teste novo mostrado falhando quando a função é quebrada, e desfeito | 2 |

Os três bugs plantados:

| Função | Bug | Número errado |
| --- | --- | --- |
| `acumular_taxas` | Soma as taxas mensais em vez de compor | 2,49 em vez de 2,5146 para o IPCA de 6 meses do teste |
| `selic_diaria` | Divide a taxa anual por 252 em vez de converter por composição | 0,0591% em vez de 0,0551% ao dia (cerca de 7% maior) |
| `media_ultimos` | Divide por `n` mesmo quando a lista tem menos de `n` valores | 1,2 em vez de 2,0 em `media_ultimos([1, 2, 3], 5)` |

Uma solução de referência (`taxa_real` já está certa e não deve ser alterada):

```python
def acumular_taxas(taxas_pct):
    fator = 1.0
    for t in taxas_pct:
        fator *= 1 + t / 100
    return (fator - 1) * 100

def selic_diaria(selic_anual_pct):
    return ((1 + selic_anual_pct / 100) ** (1 / 252) - 1) * 100

def media_ultimos(valores, n):
    janela = valores[-n:]
    return sum(janela) / len(janela)
```

Teste novo aceito, por exemplo: `acumular_taxas([1.0, 1.0])` deve dar 2,01 (1,01 × 1,01 = 1,0201). Aceite qualquer valor com conta correta. Um diff com mudanças fora dos três bugs (reescrever o arquivo inteiro) tira 1 ponto do item de commits.

**P2 (15 pontos).** O corretor lê `classificar.py`, `resultados.csv` e `p2-analise.md`, confere as contas e roda o script se a chave estiver disponível (custo esperado abaixo de US$ 0,02). **O corretor nunca deve imprimir a chave.**

| Item | Pontos |
| --- | --- |
| Estimativa prévia com `calculadora_custo.py --tokens 700 --saida 1024 --chamadas 64 --offline`: US$ 0,0372 (anotada antes da execução) | 2 |
| Código: `anthropic.Anthropic()` sem chave no texto, `model="claude-haiku-5-5"`, sem `temperature`, `max_tokens=1024`, sistema separado em `system`, lê o texto do bloco `type == "text"` | 2 |
| Os dois prompts: v1 curto e v2 com 3 exemplos em `<examples>`, sem usar os 16 trechos | 2 |
| `resultados.csv` com 64 linhas e as colunas pedidas | 2 |
| Custo a partir de `usage` com os preços corretos (US$ 0,10 e US$ 0,50 por milhão) e soma que bate com o total impresso | 2 |
| Acerto e erro padrão por prompt corretos, com $`n = 32`$ por prompt | 1 |
| Teto de US$ 0,10 no script e checagem de `stop_reason` | 2 |
| `p2-analise.md`: conclusão que respeita o ruído, comparação custo real contra estimado, um erro analisado | 2 |

Conta do pior caso: 700 × 0,10 / 1.000.000 = US$ 0,00007 de entrada e 1.024 × 0,50 / 1.000.000 = US$ 0,000512 de saída, ou US$ 0,000582 por chamada; 64 chamadas somam US$ 0,0372. Na prática o custo fica entre US$ 0,002 e US$ 0,02, porque a saída é de poucos tokens.

Resultado esperado: a v2 (com exemplos) costuma acertar um pouco mais, mas com 32 respostas por prompt o erro padrão fica perto de 7 a 8 pontos percentuais: uma diferença de 5 a 10 pontos não é conclusiva. Os trechos 7 (lucro caiu mas superou a expectativa) e 16 (projeção reduzida sem impacto) são os mais ambíguos. Não penalize discordância razoável do rótulo `esperado` se o aluno explicar.

Uma solução de referência está resumida abaixo (a leitura do CSV e a gravação do `resultados.csv` são do curso, 6.4 e 5.9):

```python
import anthropic

client = anthropic.Anthropic()  # lê ANTHROPIC_API_KEY
r = client.messages.create(
    model="claude-haiku-5-5", max_tokens=1024, system=SISTEMA_V2,
    messages=[{"role": "user", "content": f"<trecho>{entrada}</trecho>"}],
)
texto = "".join(b.text for b in r.content if b.type == "text").strip().lower()
custo = (r.usage.input_tokens * 0.10 + r.usage.output_tokens * 0.50) / 1_000_000
if r.stop_reason != "end_turn":
    print("aviso:", r.stop_reason)
```

## O que revisar abaixo de 70%

| Se errou | Revise | Refaça |
| --- | --- | --- |
| Contas de tokens, janela e histórico (objetivas b01, b02; D1) | 3.2, 3.3, 6.5 | Exercícios 3.3 (turnos e custo) e 6.5 (entrada de 20 turnos) |
| Preço, lote, cache (b04, b14; D1, D3) | 3.8, 6.9, 6.10, 6.11 | Exercícios 3.8 (intermediário) e 6.9 (custo com e sem cache) |
| Temperatura, alucinação (b03; D2) | 3.4, 3.6 | Exercícios 3.4 e 3.6 (softmax e probabilidade acumulada) |
| Claude Code: checkpoints, permissões, hooks, revisão (b05, b06, b07; P1) | 4.2, 4.4, 4.7, 4.11 | O roteiro do 4.11 com `rendimento.py` e a tabela de oito passos |
| Prompts: exemplos, formato, documentos, testes (b08, b09, b10, b11; D3; P2) | 5.3, 5.4, 5.7, 5.9 | Exercícios 5.9 (casos de teste e erro padrão) |
| API: chave, saída estruturada, erros (b12, b13, b15; P2) | 6.3, 6.7, 6.12 | Exercícios 6.3 (plano de vazamento), 6.7 e 6.12 |

Abaixo de 70%, o corretor lista os capítulos em ordem de prioridade e diz que o aluno pode refazer a prova depois de revisar.
