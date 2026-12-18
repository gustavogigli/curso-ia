# Gabarito da prova do bloco E

As respostas das objetivas, com explicação, estão em `bloco-e.json` (o hub usa esse arquivo na parte objetiva). Este arquivo traz a rubrica das partes 2 e 3 para o subagente corretor.

**Pontuação:** objetivas 40 (2,67 por questão), discursivas 30, práticas 30. Aprovação: 70 pontos. Resposta correta sem a conta vale metade do critério; diferença de arredondamento na última casa não tira ponto.

## Parte 2. Discursivas

**D1 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) Por matriz: $`r(d+k) = 8 \times (4.096 + 4.096) = 65.536`$. Modelo: $`32 \times 4 \times 65.536 = 8.388.608`$ (cerca de 8,4 milhões), ou 0,12% de 7 × 10⁹. Uma matriz completa tem 16.777.216 valores, então cada adaptador é 0,39% dela | 3 (1 + 1 + 1) |
| (b) bf16: 7 × 10⁹ × 2 bytes = 14 GB; 4 bits: 7 × 10⁹ × 0,5 byte = 3,5 GB; ajuste completo: 7 × 10⁹ × 16 = 112 GB | 2 |
| (c) Base em 4 bits 3,5 GB; escalas 7 × 10⁹ × 0,127 / 8 = 0,111 GB; adaptador: 8.388.608 × 12 bytes = 0,101 GB. Total ≈ 3,71 GB. Cabe com folga nos 15 GB. Não garante que rode, porque faltam as ativações (dependem do lote e do tamanho do contexto e somam alguns GB) e o espaço de picos do carregamento | 3 (2 pela soma, 1 pela ressalva) |
| (d) $`s = 0{,}35/7 = 0{,}05`$; $`q = (5, -1, 7, -3)`$ (4,8 arredonda a 5; −1,4 a −1; −3,2 a −3); $`\hat w = (0{,}25; -0{,}05; 0{,}35; -0{,}15)`$; erros (0,01; 0,02; 0; 0,01), maior 0,02. Com o 2,10: $`s = 0{,}30`$; $`q = (1, 0, 1, -1, 7)`$; $`\hat w = (0{,}3; 0; 0{,}3; -0{,}3; 2{,}1)`$; erros (0,06; 0,07; 0,05; 0,14), o maior 7 vezes o anterior: o valor atípico estica a escala e achata os pesos pequenos. Por isso se quantiza em blocos pequenos, cada um com a sua escala | 2 (1 + 1) |

**D2 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) Com modelo igual à referência, as razões em log são 0, a margem é 0, $`\sigma(0) = 0{,}5`$ e a perda é $`-\ln 0{,}5 = \ln 2 = 0{,}6931`$ | 2 |
| (b) Razão da boa: $`-20 - (-22) = +2`$; razão da ruim: $`-31 - (-30) = -1`$; margem $`0{,}1 \times (2 - (-1)) = 0{,}3`$; $`\sigma(0{,}3) = 0{,}5744`$; perda $`-\ln 0{,}5744 = 0{,}5544`$ | 3 (1 + 1 + 1) |
| (c) Margem $`0{,}5 \times 3 = 1{,}5`$; $`\sigma(1{,}5) = 0{,}8176`$; perda 0,2014. $`\beta`$ é o freio (a força da penalidade KL implícita): ele multiplica as razões, então com $`\beta`$ grande uma pequena mudança em relação à referência já satura a margem e a perda cai, e o treino para de empurrar o modelo para longe dela; com $`\beta`$ pequeno é preciso se afastar mais para a margem crescer | 2 (1 conta, 1 interpretação) |
| (d) Gradiente com $`m = 0{,}3`$: $`-(1 - 0{,}5744) = -0{,}4256`$; com $`m = 3{,}0`$: $`\sigma(3) = 0{,}9526`$ e $`-(1 - 0{,}9526) = -0{,}0474`$. Pares já resolvidos (margem grande) quase não contribuem; o treino se concentra nos pares em que o modelo ainda erra | 3 (1 + 1 + 1) |

**D3 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| (a) Entrada: $`400 \times 0{,}10 / 10^6 = \text{US\$ } 0{,}00004`$; saída: $`1.800 \times 0{,}50 / 10^6 = \text{US\$ } 0{,}0009`$; total US$ 0,00094 por pergunta, US$ 1,41 por mês | 2 |
| (b) Custo por pergunta com N = 5: $`5 \times 0{,}00094 = 0{,}0047`$ e US$ 7,05 por mês. Custo por acerto: uma amostra $`0{,}00094/0{,}6 = \text{US\$ } 0{,}001567`$; votação $`0{,}0047/0{,}834 = \text{US\$ } 0{,}005635`$, ou 3,6 vezes mais por resposta certa (o acerto sobe 1,39 vez, e o custo, 5 vezes) | 3 (1 + 1 + 1) |
| (c) $`1 - 0{,}4^3 = 0{,}936`$; custo por pergunta $`3 \times 0{,}00094 = \text{US\$ } 0{,}00282`$. Só vale com verificador (o *pass@k* supõe que se reconhece a resposta certa) | 2 |
| (d) Entrada $`400 \times 4 / 10^6 = 0{,}0016`$; saída $`10.300 \times 20 / 10^6 = 0{,}206`$; US$ 0,2076 por pergunta e US$ 311,40 por mês, cerca de 221 vezes o Haiku com uma amostra. Aceitável se o erro for caro (precificação de uma carteira, parecer) e o eval mostrar ganho de qualidade que o Haiku, mesmo com votação, não alcança | 3 (2 contas, 1 critério) |

## Parte 3. Práticas

**P1 (15 pontos).** O corretor roda `python calculadora.py` na pasta `p1` e compara com `p1-saida.txt`.

Valores esperados:

| Item | Valor |
| --- | --- |
| Parâmetros do adaptador | 26.148.864 (0,87% de 3 × 10⁹): atenção $`4 \times 16 \times 6.144 = 393.216`$ e MLP $`3 \times 16 \times 11.264 = 540.672`$ por camada, 933.888 × 28 |
| Memória dos pesos | 16 bits: 6,0 GB; 8 bits: 3,0 GB; 4 bits: 1,5 GB |
| Ajuste completo | 48 GB |
| QLoRA | 1,5 + 0,048 + 0,314 = 1,861 GB (sem ativações) |
| `bloco_a`, 4 bits | $`s = 0{,}05`$; $`q = (5, -1, 7, -3)`$; maior erro 0,02; erro médio 0,01 |
| `bloco_a`, 8 bits | $`s = 0{,}00276`$; $`q = (87, -25, 127, -58)`$; maior erro 0,0011 |
| `bloco_b`, 4 bits | $`s = 0{,}3`$; $`q = (1, 0, 1, -1, 7)`$; maior erro 0,14; erro médio 0,064 |
| `bloco_b`, 8 bits | $`s = 0{,}01654`$; maior erro 0,008 |
| DPO | `par1`: margem 0,3, perda 0,5544, gradiente −0,4256; `par2`: margem 1,5, perda 0,2014, gradiente −0,1824; `par3`: margem 0, perda 0,6931, gradiente −0,5 |
| Imagens | 1000 × 1000: 1.296 tokens, US$ 0,00013; 1920 × 1080: 2.691 tokens, US$ 0,00027; 1400 × 700: 1.250 tokens, US$ 0,000125 |
| PDF inteiro | 153.400 tokens: US$ 0,0767; 228.400 tokens: US$ 0,1142 (faixa de US$ 0,50 por milhão) |
| Recorte de 20 páginas | 61.360 tokens: US$ 0,0061; 91.360 tokens: US$ 0,0091 (faixa de US$ 0,10 por milhão) |

| Item | Pontos |
| --- | --- |
| `params_lora` e `params_modelo` corretos (26.148.864) | 3 |
| `memoria_gb`, ajuste completo e QLoRA (48 GB e 1,86 GB) | 3 |
| `quantizar` correta para os dois blocos e as duas larguras de bits | 3 |
| `perda_dpo` correta para os três pares (inclui margem e gradiente) | 2 |
| Tokens de imagem e custo do PDF com a faixa de preço certa (o erro típico é cobrar tudo a US$ 0,10) | 2 |
| `p1-notas.md`: (i) cabe: completo (48 GB) não, bf16 (6 GB de pesos) só para inferência, QLoRA sim; (ii) o valor atípico 2,10 estica a escala, a solução é quantizar em blocos pequenos; (iii) $`\beta`$ maior dá margem maior para a mesma mudança e perda menor, mas freia o afastamento da referência no treino; (iv) 8,4 a 12,5 vezes, porque o recorte cai abaixo de 100 mil tokens e muda a faixa de preço | 2 |

Solução de referência (trecho central):

```python
import math

def params_lora(d, k, r):
    return r * (d + k)

def params_modelo(m):
    r = m["r"]
    por_camada = sum(g["quantidade"] * params_lora(g["linhas"], g["colunas"], r)
                     for g in m["matrizes_por_camada"].values())
    return por_camada * m["camadas"]

def memoria_gb(params, bits):
    return params * bits / 8 / 1e9

def quantizar(bloco, bits):
    qmax = 2 ** (bits - 1) - 1
    s = max(abs(w) for w in bloco) / qmax
    q = [round(w / s) for w in bloco]
    rec = [x * s for x in q]
    return s, q, rec, [abs(a - b) for a, b in zip(bloco, rec)]

def perda_dpo(lw, lwr, ll, llr, beta):
    margem = beta * ((lw - lwr) - (ll - llr))
    sig = 1 / (1 + math.exp(-margem))
    return margem, sig, -math.log(sig), -(1 - sig)

def tokens_imagem(L, A):
    return math.ceil(L / 28) * math.ceil(A / 28)
```

**P2 (15 pontos).** O corretor abre `p2-saida.txt`, `p2-resultados.json`, os scripts e `p2-votacao.md`, e recalcula custo e métricas a partir do JSON. **Nunca imprimir a chave.** Se não houver chave nem saída real, os itens de evidência, métricas e custo ficam sem pontos; diga como configurar a chave (6.2 e 6.3).

Preços teóricos esperados (cupom anual, desconto anual):

| id | Cupom | Face | Anos | Taxa | Preço |
| --- | --- | --- | --- | --- | --- |
| 1 | 8% | 1.000 | 5 | 11% | 889,12 |
| 2 | 10% | 1.000 | 3 | 12% | 951,96 |
| 3 | 6% | 1.000 | 4 | 9% | 902,81 |
| 4 | 12% | 1.000 | 2 | 10% | 1.034,71 |
| 5 | 9% | 1.000 | 6 | 7,5% | 1.070,41 |
| 6 | 5% | 500 | 3 | 8% | 461,34 |
| 7 | 7% | 1.000 | 8 | 10% | 839,95 |
| 8 | 11% | 1.000 | 4 | 13% | 940,51 |
| 9 | 4% | 1.000 | 5 | 6% | 915,75 |
| 10 | 10% | 2.000 | 2 | 9% | 2.035,18 |

| Item | Pontos |
| --- | --- |
| Evidências: `p2-saida.txt` com os 10 títulos e 5 respostas cada, e `p2-resultados.json` com 50 chamadas e `usage` | 3 |
| `preco` correto (tabela acima) e extração do número com regex, tolerância de R$ 0,05, votação pela moda | 3 |
| Métricas: acerto por amostra (de 50), acerto da votação (de 10), *pass@5*, Wilson de 95% da votação (por exemplo 9 de 10: de 60% a 98%; 10 de 10: de 72% a 100%) | 3 |
| Custo: a conta antes (até US$ 0,021 no pior caso), o custo real pelo `usage` (esperado entre US$ 0,005 e US$ 0,021; qualquer valor acima de US$ 0,10 mostra que o teto falhou) e o custo por acerto (uma amostra contra votação, com a votação cerca de 5 vezes mais cara por pergunta) | 3 |
| Conclusão honesta: $`n = 10`$ dá intervalos largos e não prova diferença entre uma amostra e a votação; em problemas com contas exatas o modelo costuma acertar quase sempre, então não há muito a ganhar; votação não ajuda com erro sistemático (um viés ou uma fórmula mal entendida repetida em todas as amostras) | 3 |

## O que revisar abaixo de 70%

| Se errou | Revise | Refaça |
| --- | --- | --- |
| Prompt, RAG ou fine-tuning; custo (e01, e13; D3) | 13.1, 14.5, 6.11 | A conta de equilíbrio do 13.1 com os seus números |
| LoRA, QLoRA e quantização (e02, e03, e10; D1; P1) | 13.2, 13.3 | Os programas do 13.2 e o teste local do 13.3 |
| Modelos locais e multimodal (e04, e05; P1) | 13.4, 13.5 | A calculadora de memória do 13.4 e a conta de tokens de imagem do 13.5 |
| RLHF, DPO, raciocínio (e06, e07; D2, D3; P2) | 13.7, 13.8 | O programa de votação do 13.8 e a perda do DPO à mão |
| Interpretabilidade e leitura de artigos (e08, e09) | 13.9, 13.10 | O programa do autoencoder esparso e a leitura guiada do 13.10 |
| Tendências, economia e carreira (e11, e12, e14, e15) | 14.1, 14.3, 14.6, 14.7 | Os exercícios do 14.1 e do 14.7 |

Abaixo de 70%, o corretor lista os capítulos em ordem de prioridade e diz que o aluno pode refazer a prova depois de revisar.
