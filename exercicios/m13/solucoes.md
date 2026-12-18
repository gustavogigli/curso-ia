# Soluções do módulo 13

Convenção: custos com o Claude Haiku 5.5 (US$ 0,10 por milhão de tokens de entrada e US$ 0,50 de saída). Saídas de scripts com números aleatórios podem diferir um pouco no seu computador.

## 13.1 Prompt, RAG ou fine-tuning

**Básico.** Com Sonnet 5.5 (US$ 2 de entrada e US$ 10 de saída por milhão):

- A (prompt com tudo, sem cache): (60.100 × 2 + 300 × 10) / 10⁶ = US$ 0,1232 por chamada, ou **US$ 1.232 por mês** em 10 mil chamadas.
- C (RAG, 2.100 tokens de entrada): (2.100 × 2 + 300 × 10) / 10⁶ = US$ 0,0072 por chamada, ou **US$ 72 por mês**.
- Equilíbrio do fine-tuning: economia por chamada = 1.400 × 2 / 10⁶ = US$ 0,0028; 25 / 0,0028 ≈ **8.929 chamadas**. Com um modelo mais caro, o ajuste fino se paga bem mais cedo: o preço do token de entrada multiplica a economia.

**Intermediário.**

(a) **RAG** (ou documento no prompt com cache): o regulamento muda todo mês e é um fato, não um comportamento. Fine-tuning ficaria desatualizado.
(b) **Fine-tuning** de um modelo menor (ou, antes, prompt com saída estruturada): formato rígido, volume de 3 milhões por mês; o prompt de instruções repetido em todas as chamadas custa caro, e um modelo pequeno ajustado pode ser mais barato e rápido. Medir antes com evals.
(c) **Prompt**: 20 resumos por mês não justificam nada além de um bom prompt com exemplos do tom da equipe.

**Desafio.** Uma versão simples:

```python
def escolher(volume_mensal, base_muda, formato_rigido, dados_sensiveis):
    if dados_sensiveis:
        return "Modelo aberto local (13.4); prompt ou RAG primeiro, fine-tuning so se faltar forma."
    if base_muda:
        return "RAG (ou documento no prompt com cache): fatos que mudam nao vao para os pesos."
    if formato_rigido and volume_mensal >= 1_000_000:
        return "Fine-tuning de modelo aberto: forma fixa em volume enorme pode compensar."
    if formato_rigido:
        return "Prompt com exemplos e saida estruturada (6.7)."
    return "Prompt bem escrito, com evals."
```

Saída com os cenários (20, falso, falso, falso), (3.000.000, falso, verdadeiro, falso), (10.000, verdadeiro, falso, falso), (5.000, falso, verdadeiro, verdadeiro) e (2.000.000, falso, verdadeiro, falso):

```text
Prompt bem escrito, com evals.
Fine-tuning de modelo aberto: forma fixa em volume enorme pode compensar.
RAG (ou documento no prompt com cache): fatos que mudam nao vao para os pesos.
Modelo aberto local (13.4); prompt ou RAG primeiro, fine-tuning so se faltar forma.
Fine-tuning de modelo aberto: forma fixa em volume enorme pode compensar.
```

Variáveis que ficaram de fora: qualidade medida em evals (a mais importante), latência exigida, custo de hospedagem e de manutenção, necessidade de citar fontes, regulação e a disponibilidade de fine-tuning no provedor.

## 13.2 LoRA e QLoRA

**Básico.** r(d + k) = 8 × (768 + 768) = **12.288** parâmetros, contra 768 × 768 = 589.824 da matriz inteira: **2,08%**.

**Intermediário.** Bloco (0,8; −0,1; 0,05; −0,6).

4 bits: s = 0,8 / 7 = 0,1143; q = (7, −1, 0, −5) (os valores antes de arredondar são 7; −0,875; 0,4375; −5,25); reconstrução (0,8; −0,1143; 0; −0,5714); erros (0; 0,0143; 0,05; 0,0286). O peso pequeno (0,05) virou zero.

8 bits: s = 0,8 / 127 = 0,0063; q = (127, −16, 8, −95); reconstrução (0,8; −0,1008; 0,0504; −0,5984); erros (0; 0,0008; 0,0004; 0,0016). Com 8 bits o erro cai uma ordem de grandeza: é a troca entre memória e precisão.

**Desafio.** Prova: cada coluna de B·A é combinação linear das r colunas de B (os coeficientes são as colunas de A), então o espaço gerado pelas colunas de B·A está contido no espaço gerado pelas r colunas de B, que tem dimensão no máximo r. Logo posto(BA) ≤ r.

Código:

```python
import numpy as np
rng = np.random.default_rng(0)
M = rng.normal(size=(64, 8)) @ rng.normal(size=(8, 64)) + 0.05 * rng.normal(size=(64, 64))
S = np.linalg.svd(M, compute_uv=False)
energia = np.cumsum(S ** 2) / np.sum(S ** 2)
print(int(np.argmax(energia >= 0.99)) + 1, energia[7])
```

Saída: `8 0.9997...`. Os 8 primeiros valores singulares carregam 99,97% da energia: o posto 8 verdadeiro aparece, e o resto é ruído.

## 13.3 Fine-tuning no Colab

**Básico.** Executando `lora_na_mao.py` com `r=1`, `r=4` e `r=16`:

| r | Treináveis | Perda final na tarefa 2 |
| --- | --- | --- |
| 1 | 128 de 5.441 (2,4%) | 0,0065 |
| 4 | 512 de 5.825 (8,8%) | 0,0012 |
| 16 | 2.048 de 7.361 (27,8%) | 0,0000 |

A tarefa nova ("somar 0,5 × primeira coluna") é simples, e o posto 1 já a captura bem (a perda cai de 0,24 para 0,0065). Postos maiores melhoram só marginalmente; em tarefas simples, `r` pequeno basta. Os números exatos variam um pouco com a versão do PyTorch.

**Intermediário.** Este exercício roda no Colab e não foi medido pelo autor, então não há números de referência. O que esperar: acerto no teste parecido entre `r=4` e `r=32` numa tarefa tão estreita, com o tempo de treino quase igual (o custo está no modelo-base, não nos adaptadores). Se `r=32` não for melhor, o posto 4 já era suficiente. Registre as duas linhas de `print_trainable_parameters()` para ver como os parâmetros treináveis crescem de forma linear com `r`.

**Desafio.** Passos: (1) acrescente 30 frases novas a `BASE` em `dados_copom.py` (10 por classe), sempre em trios para manter a divisão por `i % 3` (as duas primeiras de cada trio vão para o treino e a terceira para o teste); (2) rode `python dados_copom.py`; (3) treine e avalie. Sobre o teste fora de domínio (uma receita): o esperado é que o modelo ainda tente responder em JSON com uma das três posturas, o que mostra que o ajuste fixou o **formato** (generalização do formato) mas não ensinou a recusar. Isso é um sinal comum de ajuste estreito; se ele perder a capacidade de conversar em outras tarefas, aí é esquecimento. Para medir, rode as mesmas perguntas gerais antes e depois.

## 13.4 Modelos abertos locais

**Básico.** Modelo de 14B: Q4_K_M = 14 × 4,85 / 8 = **8,5 GB**; Q8_0 = 14 × 8,5 / 8 = **14,9 GB**. Com 16 GB de RAM e 30% de folga, o disponível é cerca de 11 GB: o Q4_K_M cabe com contexto curto (8,5 GB mais cerca de 1 GB de KV cache, perto do limite), o Q8_0 não cabe.

**Intermediário.** Não há resposta única. Sugestão de tabela: pergunta, modelo A, modelo B, tempo, tokens por segundo (o `--verbose` imprime `eval rate`). Critério prático: escolha o menor modelo que acerta as 5 perguntas, porque ele é mais rápido e deixa memória livre.

**Desafio.** Um `resumir_local.py` simples:

```python
import sys, time
from chat_local import pergunta

texto = open(sys.argv[1], encoding="utf-8").read()
t0 = time.time()
resumo = pergunta("Resuma em 3 frases, em portugues:\n\n" + texto)
seg = time.time() - t0
print(resumo)
tokens_ent = len(texto) / 3.5
tokens_sai = len(resumo) / 3.5
custo = (tokens_ent * 0.10 + tokens_sai * 0.50) / 1_000_000
print(f"\ntempo: {seg:.1f} s | custo equivalente no Haiku 5.5: US$ {custo:.6f}")
```

Para um texto de 10.000 caracteres (cerca de 2.900 tokens) e um resumo de 400 caracteres (cerca de 115 tokens): entrada 2.900 × 0,10 / 10⁶ = US$ 0,00029; saída 115 × 0,50 / 10⁶ = US$ 0,00006; total cerca de **US$ 0,00035** por resumo. Em mil resumos, US$ 0,35: o local só compensa por privacidade.

## 13.5 Multimodal

**Básico.** 1.400 × 900: ⌈1.400/28⌉ = 50 e ⌈900/28⌉ = 33; 50 × 33 = **1.650 tokens**; custo 1.650 × 0,10 / 10⁶ = **US$ 0,000165**. Como o lado maior (1.400) é menor que 2.576, não há redução.

**Intermediário.** Não há resposta única. Roteiro: (a) `triagem_pdf.py release.pdf`; (b) `pymupdf.open("release.pdf")[pagina].get_text()` na página da demonstração de resultados; (c) conferir receita − custos − despesas = lucro. Em PDFs com camada de texto, a extração com PyMuPDF costuma ser exata nos dígitos e a visão erra mais; em tabelas com colunas coladas, o texto extraído pode vir bagunçado e a visão ajuda. Custo de uma página pela API: no máximo 4.568 tokens × 0,10 / 10⁶ = US$ 0,00046.

**Desafio.**

```python
def verifica(d, tol=0.5):
    avisos = []
    seg = d.get("segmentos")
    if seg and d.get("receita_total") is not None:
        if abs(sum(seg.values()) - d["receita_total"]) > tol:
            avisos.append(f"segmentos somam {sum(seg.values()):.1f}, total informado {d['receita_total']:.1f}")
    if None not in (d.get("receita_total"), d.get("custos"), d.get("lucro")):
        if abs(d["receita_total"] - d["custos"] - d["lucro"]) > tol:
            avisos.append("receita - custos nao fecha com o lucro")
    return avisos
```

Com `{"segmentos": {"A": 600, "B": 500}, "receita_total": 1200, ...}` devolve `['segmentos somam 1100.0, total informado 1200.0']`; com segmentos 600 e 600 devolve `[]`. A tolerância existe porque releases arredondam.

## 13.6 Voz

**Básico.** 100 horas = 6.000 minutos. `gpt-transcribe`: 6.000 × 0,0045 = **US$ 27**. Scribe v3: 100 × 0,20 = **US$ 20**. Local: **US$ 0** (mais tempo e o seu computador). Confira os preços na data em que for usar.

**Intermediário.** No PowerShell: `Measure-Command { python transcrever_local.py audio.m4a base }` e depois com `small`. O esperado: `small` leva mais tempo e erra menos nomes e siglas; `base` é mais rápido. Conte as diferenças com uma ferramenta de comparação do VS Code (clique direito, "Comparar selecionados") entre o texto lido e o transcrito.

**Desafio.** Um `resumir_transcricao.py` com o Haiku 5.5:

```python
import sys
import anthropic

texto = open(sys.argv[1], encoding="utf-8").read()
cliente = anthropic.Anthropic()
r = cliente.messages.create(
    model="claude-haiku-5-5",
    max_tokens=800,
    messages=[{"role": "user", "content":
               "Resuma em 5 topicos, citando os numeros (Selic, IPCA, projecoes):\n\n" + texto}],
)
print(r.content[-1].text)
c = (r.usage.input_tokens * 0.10 + r.usage.output_tokens * 0.50) / 1_000_000
print(f"custo real: US$ {c:.6f}")
```

Não testado com chave (requer API). Estimativa: uma hora de fala, cerca de 15.000 tokens, custa US$ 0,0015 de entrada e US$ 0,0004 de saída (800 tokens): menos de **US$ 0,002**.

## 13.7 RLHF, DPO

**Básico.** Com β = 0,5, a margem é 0,5 × (1,0 − (−1,0)) = 1,0 e a perda é −ln σ(1,0) = **0,3133** (contra 0,5981 com β = 0,1). β multiplica a diferença das razões de log-probabilidade: com β maior, a mesma mudança nas probabilidades produz uma margem maior (perda cai mais rápido) e, equivalentemente, o modelo precisa se afastar menos da referência para ganhar a mesma margem. O papel de freio é o inverso: β alto prende o modelo perto da referência.

**Intermediário.** Com referência igual ao modelo, as razões em log são zero, a margem é 0 e a perda é **ln 2 = 0,6931**. Se o modelo trocar de lado (boa −15, ruim −12, referência −12 e −15), as razões são −3 (boa) e +3 (ruim): margem = 0,1 × (−3 − 3) = −0,6 e perda = ln(1 + e^0,6) = **1,0375**: perda maior que a inicial, porque o modelo piorou a preferência.

**Desafio.** Pontos esperados: quem escolhe (especialistas em política monetária, com um critério escrito: fidelidade ao texto, números corretos, concisão); como medir concordância (duas pessoas rotulam os mesmos pares e se calcula a concordância, por exemplo kappa de Cohen); vieses (preferir respostas longas, tom confiante, concordar com a pergunta); e a decisão: para resumos de ata, **prompt com exemplos e RAG** costumam bastar (13.1); DPO só entraria se houvesse um estilo difícil de descrever e volume que pague o custo.

## 13.8 Modelos de raciocínio

**Básico.** P = 100/1,08 + 100/1,08² + 1.100/1,08³ = 92,59 + 85,73 + 873,22 = **R$ 1.051,54**. Como a taxa de desconto (8%) é menor que o cupom (10%), o título negocia com **ágio** (preço acima do valor de face).

**Intermediário.** Com `n_erradas=1`, a única resposta errada recebe toda a probabilidade de erro (0,6). Para p = 0,4 a "mais votada" passa a ser a errada: a acurácia da votação cai para 0,404 (N=1), 0,318 (N=5), 0,216 (N=15) e 0,102 (N=40). Votar amplifica a resposta mais provável: se for a errada, amplifica o erro. Com erros espalhados (4 respostas erradas diferentes), a certa vence mesmo com p < 0,5.

**Desafio.** Roteiro: 10 perguntas com gabarito (ex.: preço de título, VPL, valor futuro, taxa efetiva anual a partir de mensal), para cada modo (`thinking={"type": "disabled"}`, esforço `low`, esforço `high`) conte acertos comparando o número final com tolerância e some o custo a partir de `usage`. Não foi executado com chave pelo autor. Em geral, o acerto melhora de `disabled` para `low` e satura antes de `high`; o custo cresce com o esforço.

## 13.9 Interpretabilidade

**Básico.** Neurônio = uma transação individual (um número, sem significado isolado). Feature = um padrão que se repete e tem significado ("aluguel"), formado por muitos neurônios. Circuito = a cadeia de padrões que leva de uma entrada a uma saída (como o dinheiro do salário vira o pagamento do aluguel).

**Intermediário.** Com `N_DIM = 12` (sem superposição), numa execução do autor: λ = 0 dá 11,3 unidades ativas por exemplo e cosseno médio 0,65; λ = 0,05 dá 0,8 unidade ativa e cosseno 0,97. Mesmo sem superposição a esparsidade ajuda muito, porque separa o que de outro modo seria uma mistura. Com `N_FEAT = N_DIM = N_LAT = 6`, λ = 0 deu 0,7 unidade ativa e cosseno 0,73; λ = 0,05 deu 0,4 e 0,91. Os valores variam de execução para execução.

**Desafio.** Acrescente ao final do programa:

```python
for l1 in (0.0, 0.05):
    sae = treina(l1)
    cols = sae.dec.weight.detach()
    cols = cols / cols.norm(dim=0, keepdim=True)
    cos = (cols.T @ direcoes.T).abs()          # unidades x conceitos verdadeiros
    mono = poli = 0
    for u in range(cos.shape[0]):
        parecidos = int((cos[u] > 0.8).sum())
        mono += parecidos == 1
        poli += parecidos >= 2
    print(f"L1={l1}: unidades monossemanticas={mono}, polissemanticas={poli}")
```

Numa execução do autor: `L1=0.0: monossemanticas=2, polissemanticas=3` e `L1=0.05: monossemanticas=3, polissemanticas=7`. O resultado depende do limiar (0,8) e da semente, e com 12 conceitos em 6 dimensões algumas direções verdadeiras são naturalmente parecidas entre si: por isso "polissemântica" aparece mesmo com esparsidade. A leitura honesta é que o SAE de brinquedo melhora a recuperação, mas não é perfeito; com SAEs reais de milhões de features a situação é bem mais complexa.

## 13.10 Ler um paper

**Básico.** Confira com a Figura 1 do artigo: codificador com N = 6 camadas, cada uma com atenção multicabeça e rede posição a posição, cada subcamada com conexão residual e normalização; decodificador com atenção mascarada, atenção sobre a saída do codificador e rede posição a posição.

**Intermediário.** (a) Embedding: 18.944.000 / 63.082.496 = **30,0%** do total. (b) Rede posição a posição: 2.099.712 contra 1.050.624 da atenção: **cerca de 2 vezes** (a rede tem o dobro de parâmetros da atenção em cada camada). (c) n²d = nd² ⇒ n = d = **512**: abaixo disso a auto-atenção é mais barata que a recorrente; acima, mais cara.

**Desafio.** Roteiro da ficha: problema (adaptar modelos enormes sem retreinar tudo), contribuição (matrizes de posto baixo), método (W + BA), evidência (GPT-3 175B, redução de cerca de 10.000 vezes nos parâmetros treináveis e 3 vezes na memória), ablações (posto, matrizes onde aplicar), limites (confira a seção de limitações no PDF), reprodução (código no repositório do artigo). Conta de parâmetros: r(d + k) como no 13.2.
