# Prova do bloco E: Avançado

Módulos 13 (Tópicos avançados) e 14 (Fronteira e carreira).

| Parte | Formato | Pontos | Tempo sugerido |
| --- | --- | --- | --- |
| 1. Objetivas | 15 questões no modo prova do site | 40 | 30 min |
| 2. Discursivas | 3 questões, respostas num arquivo | 30 | 30 min |
| 3. Práticas | 2 tarefas no seu computador | 30 | 30 min |
| Total | | 100 | 90 min |

**Aprovação: 70 pontos.** Sem consulta à apostila durante a prova. Pode usar calculadora, planilha, `python -c`, o `help()` do Python e a ajuda dos próprios scripts, como usaria no trabalho. Mostre as contas: resposta sem conta vale metade.

O gabarito fica em `provas/gabaritos/`. Código de honra: abra só depois de entregar.

**Preços usados na prova (Haiku 5.5):** US$ 0,10 por milhão de tokens de entrada (até 100 mil tokens por prompt; acima disso, US$ 0,50) e US$ 0,50 por milhão de saída. Opus 5.5: US$ 4 por milhão de entrada e US$ 20 por milhão de saída. Tokens de raciocínio são cobrados como saída.

**Custo de API da prova: abaixo de US$ 0,20.** Só a tarefa P2 usa API; a conta está na própria tarefa.

## Como entregar

1. Crie a pasta `C:\Users\<você>\cursos\provas\bloco-e`.
2. Faça a parte 1 no site: menu **Modo prova** → **Prova do bloco E**. Anote a nota e as questões que errou num arquivo `objetivas.txt` dentro da pasta.
3. Escreva as respostas da parte 2 em `discursivas.md`, na mesma pasta, com as contas.
4. Faça a parte 3 seguindo as instruções de cada tarefa (subpastas `p1` e `p2`). Nunca coloque a chave da API em nenhum arquivo da entrega.
5. No Claude Code, dentro da pasta do curso, peça: `use o subagente corretor para corrigir a minha prova do bloco E, que está em C:\Users\<você>\cursos\provas\bloco-e`.

## Parte 1. Objetivas (40 pontos)

As 15 questões estão no modo prova do site, com cronômetro de 30 minutos. Cada questão vale 40 ÷ 15 ≈ 2,67 pontos.

## Parte 2. Discursivas (30 pontos, 10 cada)

Responda com as contas e uma conclusão de 2 a 4 linhas em cada questão.

**D1. (LoRA, QLoRA e quantização, capítulos 13.2 e 13.3)** Um modelo de 7 bilhões de parâmetros (7 × 10⁹) tem 32 camadas e $`d = 4.096`$. Você aplica LoRA de posto $`r = 8`$ nas quatro matrizes de atenção de cada camada ($`\mathbf{W}_Q, \mathbf{W}_K, \mathbf{W}_V, \mathbf{W}_O`$, todas $`4.096 \times 4.096`$).

- (a) Quantos parâmetros treináveis tem o adaptador de uma matriz? E o modelo todo? Que fração dos 7 bilhões isso é, e que fração de uma matriz $`4.096 \times 4.096`$ completa cada adaptador representa? (3 pontos)
- (b) Memória dos pesos em bf16 (16 bits) e em 4 bits, e do ajuste completo com Adam pela regra de 16 bytes por parâmetro. (2 pontos)
- (c) Memória do QLoRA, sem contar ativações: base em 4 bits, mais as escalas da dupla quantização (0,127 bit por parâmetro da base), mais o adaptador com 12 bytes por parâmetro treinável (2 do adaptador em bf16, 2 do gradiente e 8 dos dois estados do Adam em fp32). Cabe nos cerca de 15 GB do Colab grátis? Por que isso ainda não garante que o treino rode? (3 pontos)
- (d) Quantização de 4 bits com escala pelo maior valor absoluto, $`s = \max|w| / 7`$ e $`q = \text{round}(w/s)`$. Para o bloco $`\mathbf{w} = (0{,}24;\ -0{,}07;\ 0{,}35;\ -0{,}16)`$, calcule $`s`$, $`q`$, os valores reconstruídos $`\hat w = q\,s`$ e o maior erro. Depois acrescente ao bloco o valor 2,10 (um valor atípico) e refaça: o que acontece com o erro dos outros quatro pesos e o que isso ensina sobre quantizar em blocos pequenos? (2 pontos)

**D2. (A perda do DPO, capítulo 13.7)** Um par de preferência tem uma resposta boa $`y_w`$ e uma ruim $`y_l`$. Log-probabilidades das respostas inteiras (a soma sobre os tokens): modelo em treino, $`\log\pi_\theta(y_w) = -20{,}0`$ e $`\log\pi_\theta(y_l) = -31{,}0`$; modelo de referência, $`\log\pi_{\text{ref}}(y_w) = -22{,}0`$ e $`\log\pi_{\text{ref}}(y_l) = -30{,}0`$. A perda é $`-\ln\sigma(m)`$, com a margem $`m = \beta\,[(\log\pi_\theta(y_w) - \log\pi_{\text{ref}}(y_w)) - (\log\pi_\theta(y_l) - \log\pi_{\text{ref}}(y_l))]`$.

- (a) Quanto vale a perda no início do treino (modelo igual à referência)? Por quê? (2 pontos)
- (b) Calcule as duas razões em log, a margem e a perda com $`\beta = 0{,}1`$. (3 pontos)
- (c) Repita com $`\beta = 0{,}5`$. O que o $`\beta`$ controla e por que um valor maior mantém o modelo mais perto da referência? (2 pontos)
- (d) O gradiente da perda em relação à margem é $`-(1 - \sigma(m))`$. Calcule-o para a margem do item (b) e para uma margem de 3,0. O que isso diz sobre pares que o modelo já resolve? (3 pontos)

**D3. (Custo de raciocínio e votação, capítulo 13.8)** Você precifica 1.500 títulos por mês com o Haiku 5.5. Cada pergunta tem 400 tokens de entrada; a saída tem 300 tokens de resposta mais 1.500 de raciocínio (1.800 tokens de saída faturados). O modelo acerta com probabilidade $`p = 0{,}6`$ numa amostra.

- (a) Custo por pergunta e por mês, com uma amostra. (2 pontos)
- (b) Votação com $`N = 5`$ amostras por pergunta (a simulação do capítulo dá 0,834 de acerto para $`p = 0{,}6`$ e $`N = 5`$). Custo por mês e custo por resposta certa, com uma amostra e com votação. Quantas vezes mais caro é cada acerto? (3 pontos)
- (c) Com um verificador perfeito e $`k = 3`$ tentativas, qual é a chance de obter uma resposta certa ($`1 - (1-p)^k`$) e quanto custa por pergunta? (2 pontos)
- (d) Para as mesmas 1.500 perguntas no Opus 5.5 com 10.000 tokens de raciocínio mais 300 de resposta, quanto custa por pergunta e por mês, e quantas vezes mais que o Haiku com uma amostra? Em que situação você aceitaria esse custo? (3 pontos)

## Parte 3. Práticas (30 pontos, 15 cada)

**P1. Calculadora de ajuste fino e quantização (capítulos 13.2, 13.5 e 13.7; sem API).** Na pasta `provas\bloco-e\p1`:

1. Copie `provas\material\bloco-e\p1_dados.json` para a pasta. Ele traz o modelo hipotético de 3 bilhões de parâmetros (28 camadas, $`d = 3.072`$, MLP de largura 8.192, $`r = 16`$), dois blocos de pesos, três pares de preferência do DPO, três imagens e as medidas de um PDF.
2. Escreva `calculadora.py` com estas funções (todas puras, sem rede): `params_lora(d, k, r)`, `params_modelo(modelo)` (soma sobre as matrizes do arquivo), `memoria_gb(params, bits)`, `quantizar(bloco, bits)` (devolve a escala, os inteiros, os valores reconstruídos e os erros absolutos; use $`q_{\max} = 2^{b-1} - 1`$), `perda_dpo(lw, lw_ref, ll, ll_ref, beta)` (devolve margem, $`\sigma`$, perda e gradiente em relação à margem) e `tokens_imagem(L, A)` ($`\lceil L/28 \rceil \times \lceil A/28 \rceil`$).
3. O script lê o JSON e imprime: os parâmetros do adaptador e a fração dos 3 bilhões; a memória dos pesos em 16, 8 e 4 bits, a do ajuste completo (16 bytes por parâmetro) e a do QLoRA (pesos em 4 bits, mais 0,127 bit por parâmetro de escalas, mais 12 bytes por parâmetro treinável); a quantização de cada bloco em 4 e em 8 bits, com o maior erro e o erro médio; a perda de cada par do DPO; os tokens e o custo de cada imagem no Haiku 5.5; e o custo do PDF inteiro (50 páginas) e do recorte de 20 páginas, nos extremos de 3.068 e 4.568 tokens por página, **aplicando a faixa de preço certa** (US$ 0,50 por milhão acima de 100 mil tokens).
4. Salve a saída em `p1-saida.txt`.
5. Em `p1-notas.md`, responda em até 4 linhas cada: (i) o modelo cabe no Colab de 15 GB em cada forma de treino? (ii) por que o `bloco_b` perde tanta precisão e o que reduz o problema? (iii) comparando `par1` e `par2`, o que o $`\beta`$ faz com a perda? (iv) quantas vezes o recorte do PDF é mais barato e por que a razão é maior que 50 ÷ 20?

**P2. Votação com o Haiku 5.5 e a conta do custo (capítulos 13.8 e 6.11).** Use o ambiente do capítulo 6.4 (`anthropic` instalado e a variável `ANTHROPIC_API_KEY`). Na pasta `provas\bloco-e\p2`:

1. Copie `provas\material\bloco-e\titulos.csv` (10 títulos com cupom anual: `cupom_pct`, `face`, `anos`, `taxa_pct`). Escreva `precificar.py` com `preco(cupom_pct, face, anos, taxa_pct)`, a soma dos fluxos descontados, que serve de gabarito dentro do seu código.
2. **Conta de custo, antes de rodar.** São 10 perguntas × 5 amostras = 50 chamadas, com cerca de 150 tokens de entrada cada e `max_tokens=800`. No pior caso: 50 × (150 × 0,10 + 800 × 0,50) / 10⁶ = US$ 0,021. Escreva essa conta no topo do script e inclua um teto de proteção: o script para se o custo acumulado passar de US$ 0,10 (abaixo do limite de US$ 0,20 desta tarefa).
3. Escreva `votacao.py`: para cada título, pergunte o preço teórico pedindo uma conta curta e a última linha no formato `RESPOSTA: 951.96`; use o Haiku 5.5 com o raciocínio desligado (`thinking={"type": "disabled"}`), sem `temperature`, e **5 amostras independentes** por título. Extraia o número com expressão regular, considere uma amostra certa se estiver a até R$ 0,05 do `preco`, e a **votação** como a resposta mais frequente (arredondada a centavos; no empate, a primeira). Some `input_tokens` e `output_tokens` de cada chamada.
4. Salve `p2-saida.txt` (uma linha por título: preço certo, as 5 respostas, o voto, certo ou errado) e `p2-resultados.json` (com os `usage` de cada chamada).
5. Em `p2-votacao.md`: (a) a conta de custo estimada e o custo real calculado pelo `usage`; (b) acerto por amostra (de 50), acerto da votação (de 10) e *pass@5* (alguma das 5 certa), com o intervalo de Wilson de 95% da votação; (c) custo por resposta certa com uma amostra e com votação; (d) uma conclusão honesta: com $`n = 10`$, o que você pode e não pode afirmar sobre a votação? Em que tipo de erro a votação não ajudaria?
