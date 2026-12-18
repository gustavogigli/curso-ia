# Soluções comentadas do módulo 8

Contas feitas com os preços de 18/12/2026: Haiku 5.5 a US$ 0,10 por milhão de tokens de entrada e US$ 0,50 de saída (acima de 100 mil tokens no prompt: US$ 0,50 e US$ 2,50); cache de prompt com escrita a 1,25 vez e leitura a 0,1 vez a entrada; `voyage-4` a US$ 0,06 por milhão de tokens. Resultados que dependem da API ou de modelo real variam de execução para execução.

## 8.1 Por que RAG

**Básico.** Inclua em `TRECHOS`, por exemplo: `"O IPCA acumulado em 12 meses segue acima do teto da meta (trecho fictício)."` e mude a pergunta para `"Como está o IPCA acumulado?"`. Palavras em comum: "ipca", "acumulado" (e talvez "como", "está", conforme o texto). O trecho novo tem a maior nota e aparece primeiro em `achados`.

**Intermediário.** 12 atas de 10.000 tokens são 120.000 tokens, acima do limite de 100 mil, então o preço é o da faixa alta (US$ 0,50 de entrada e US$ 2,50 de saída):

$$
C_A = \frac{120.000 \times 0{,}50 + 300 \times 2{,}50}{1.000.000} = \frac{60.000 + 750}{1.000.000} \approx 0{,}0608
$$

A opção B continua com 2.300 tokens de entrada (faixa baixa): $`C_B \approx 0{,}00038`$. A é cerca de $`0{,}0608 / 0{,}00038 \approx 160`$ vezes mais cara; RAG é a opção. (O texto do capítulo usa só a entrada para o exemplo de 20 atas; com a saída na faixa alta o resultado é parecido.)

**Desafio.** Altere a instrução para `"... cite o id de cada trecho usado, no formato [id=N]"` e teste:

```python
resposta = "O Comitê reduziu a Selic para 14,75% a.a. [id=1]"
print("[id=1]" in resposta)   # True
```

Com `--api`, se o modelo escrever `[id=2]` numa frase que só está no trecho 1, o teste não acusa: ele só confere que o `id` aparece, não que sustenta a frase. Verificar a sustentação é o que o capítulo 8.10 chama de fidelidade.

## 8.2 Embeddings e cosseno

**Básico.** $`\mathbf{u}\cdot\mathbf{v} = 1`$, $`\lVert\mathbf{u}\rVert = 1`$, $`\lVert\mathbf{v}\rVert = \sqrt{2}`$. Cosseno $`= 1/\sqrt{2} \approx 0{,}7071`$, ângulo de 45°:

```python
import numpy as np
u, v = np.array([1.0, 0, 0]), np.array([1.0, 1, 0])
c = u @ v / (np.linalg.norm(u) * np.linalg.norm(v))
print(c, np.degrees(np.arccos(c)))   # 0.7071067811865475 45.00000000000001
```

**Intermediário.**

```python
import numpy as np
a = np.array([1, 2, 4, 7.0]); b = np.array([2, 3, 5, 9.0])
ac, bc = a - a.mean(), b - b.mean()
print(ac @ bc / (np.linalg.norm(ac) * np.linalg.norm(bc)))   # 0.9970972362566877
print(np.corrcoef(a, b)[0, 1])                                # 0.9970972362566876
```

Os dois valores coincidem até o arredondamento: o cosseno dos vetores centralizados é a correlação de Pearson. Sem centralizar, o cosseno de `a` e `b` dá 0,99705 (contra 0,99710 centralizado), muito próximo mas diferente: a identidade só vale depois de subtrair as médias.

**Desafio.**

```python
import numpy as np

def mais_parecidos(pergunta, documentos, k):
    normas = np.linalg.norm(documentos, axis=1) * np.linalg.norm(pergunta)
    sim = documentos @ pergunta / normas
    return np.argsort(sim)[::-1][:k]

docs = np.array([[0.9, 0.4, 0.0], [0.8, 0.5, 0.1], [0.0, 0.1, 0.95], [0.5, 0.9, 0.0], [0.1, 0.0, 0.9]])
print(mais_parecidos(np.array([1.0, 0.3, 0.0]), docs, 3))   # [0 1 3]
```

`np.argsort` ordena do menor para o maior e devolve as posições; `[::-1]` inverte; `[:k]` fica com as `k` primeiras.

## 8.3 Gerando embeddings

**Básico.** Com o embedding falso, "A inflação de serviços segue pressionada." e "A inflação ao consumidor está acima da meta." têm cosseno cerca de 0,29 (compartilham "a" e "inflacao"), e cada uma com "O time venceu a final do campeonato." fica em 0,13 a 0,15. O par maior é o das duas frases sobre inflação, mas por **palavras iguais**, não por significado: "Os juros subiram" e "A taxa Selic aumentou" têm cosseno 0 (nenhuma palavra em comum), embora signifiquem quase o mesmo. Isso é o que o modelo real corrige.

**Intermediário.** $`50.000.000 / 300 \approx 166.667`$ chunks.

| Modelo | Espaço | Custo |
| --- | --- | --- |
| e5-small (384) | 166.667 × 384 × 4 ≈ 256 MB (0,26 GB) | US$ 0 |
| `voyage-4` (1.024) | 166.667 × 1.024 × 4 ≈ 683 MB (0,68 GB) | 50 × 0,06 = US$ 3,00 (zero, dentro dos 200 milhões grátis) |

**Desafio.** Resposta pessoal (depende de rodar `embeddings_reais.py local` no Windows). O esperado: o modelo real dá cosseno alto entre "juros" e "taxa Selic", e baixo entre frases de assuntos diferentes; o falso dá zero para sinônimos. Anote cinco pares com os dois valores e mostre que a ordenação do real é a mais sensata.

## 8.4 Chunking

**Básico.** $`N = \lceil (25.000 - 400) / (2.000 - 400) \rceil = \lceil 15{,}375 \rceil = 16`$.

```python
from chunking import corte_fixo
print(len(corte_fixo("a" * 25000, 2000, 400)))   # 16
```

**Intermediário.** O problema: com `(?<=[.!?])\s+`, "1." e "a.a. " viram fim de frase. Uma solução, que protege os números de lista no começo de linha e exige maiúscula ou dígito depois do ponto:

```python
import re

def corte_por_sentenca(texto, maximo):
    texto = re.sub(r"(?m)^(\d+)\.", r"\1§", texto)   # protege "1." do início de linha
    sentencas = re.split(r"(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕÇ\d])", texto.replace("\n", " "))
    chunks, atual = [], ""
    for s in sentencas:
        if atual and len(atual) + len(s) + 1 > maximo:
            chunks.append(atual)
            atual = s
        else:
            atual = (atual + " " + s) if atual else s
    if atual:
        chunks.append(atual)
    return [c.replace("§", ".") for c in chunks]
```

Teste: `"1. O Comitê manteve a taxa em 15,00% a.a. e sinalizou cautela. 2. A inflação segue alta."` com `maximo=60`. A versão original devolve `['1. O Comitê manteve a taxa em 15,00% a.a.', 'e sinalizou cautela. 2. A inflação segue alta.']` (cortou em "a.a."); a nova devolve `['1. O Comitê manteve a taxa em 15,00% a.a. e sinalizou cautela.', '2. A inflação segue alta.']`. O `§` é um marcador temporário que não aparece no texto.

**Desafio.**

```python
import re
from chunking import TEXTO

def corte_por_numero(texto):
    partes = re.split(r"(?m)^(?=\d+\.\s)", texto)   # corta antes de cada linha que começa com "N. "
    saida = []
    for p in partes:
        p = p.strip()
        m = re.match(r"(\d+)\.\s", p)
        if m:
            saida.append({"paragrafo": int(m.group(1)), "texto": p})
    return saida

for d in corte_por_numero(TEXTO):
    print(d["paragrafo"], len(d["texto"]))   # 1 140 / 2 131 / 3 148
```

`(?m)` faz o `^` valer no começo de cada linha; `(?=...)` é uma "olhada à frente" que corta sem consumir o texto.

## 8.5 Bancos vetoriais

**Básico.** Acrescente dois itens a `DOCS`, `IDS` e `FONTES` e rode duas vezes. O `upsert` usa o `id`: na segunda execução, os ids já existem e são apenas atualizados, então `count()` vai de 4 para 6 na primeira execução e fica em 6 na segunda. O contador só cresce quando o id é novo.

**Intermediário.** Com `embed_falso`, a pergunta "futebol" não tem nenhuma palavra em comum com os documentos, então todos os cossenos são 0 e **todas as distâncias são 1,0**, inclusive a do pior resultado. O documento "O time venceu a final do campeonato." não ganha prioridade: o embedding falso não sabe que futebol e campeonato são do mesmo assunto, e o desempate é arbitrário. Com um modelo real, esse documento viria primeiro.

**Desafio.**

```python
from embedding_falso import embed_falso

def buscar(colecao, pergunta, k, ata=None):
    where = {"ata": ata} if ata else None   # None = sem filtro
    r = colecao.query(
        query_embeddings=embed_falso([pergunta]).tolist(),
        n_results=k,
        where=where,
    )
    return list(zip(r["ids"][0], r["documents"][0]))

# buscar(col, "Selic", 2, "284") devolve só documentos com metadado ata == "284"
```

Com 6 documentos de duas atas (guarde `{"ata": "283"}` ou `{"ata": "284"}` em cada um), `buscar(col, "Selic", 3)` busca nas duas, e `buscar(col, "Selic", 3, "284")` só na 284 (devolve no máximo os 3 documentos dela).

## 8.6 Busca híbrida

**Básico.** Ranking A: X, Y, Z; ranking B: Z, X, Y.

| Trecho | Conta | RRF |
| --- | --- | --- |
| X | 1/61 + 1/62 | 0,03252 |
| Y | 1/62 + 1/63 | 0,03200 |
| Z | 1/63 + 1/61 | 0,03227 |

Ordem final: **X, Z, Y**. X vence por ser 1º e 2º, e Z fica em segundo por ser 1º em B, mesmo sendo último em A.

**Intermediário.** Só o termo `selic`, com $`N = 6`$, $`n_t = 1`$, $`f = 1`$, $`|D| = 9`$, $`\text{avgdl} = 9{,}667`$:

$$
\text{BM25} = 1{,}5404 \times \frac{1 \times 2{,}5}{1 + 1{,}5\,(0{,}25 + 0{,}75 \times 9/9{,}667)} = 1{,}5404 \times \frac{2{,}5}{2{,}4224} \approx 1{,}590
$$

É exatamente a metade da nota com os dois termos (3,18): cada termo contribui igual, porque ambos aparecem em um trecho só. No Python: `bm25("Selic", DOCS)[0]` dá cerca de 1,59 (o `bm25` do arquivo usa `palavras` normalizadas, igual ao cálculo).

**Desafio.**

```python
import numpy as np

def minmax(x):
    x = np.array(x, float)
    faixa = x.max() - x.min()
    return (x - x.min()) / faixa if faixa else np.zeros_like(x)

def hibrida_ponderada(pontos_bm25, similaridades, alfa):
    return alfa * minmax(pontos_bm25) + (1 - alfa) * minmax(similaridades)
```

Com `alfa = 0.5` e a pergunta "Selic 15%", o top 3 ponderado é `[0, 2, 1]` e o do RRF, `[0, 1, 2]`: concordam no 1º e divergem nos seguintes, onde as notas são quase iguais. Teste da nota discrepante: troque a nota do BM25 do documento 4 por 50. O min-max achata todas as outras notas perto de 0 (o 50 vira 1 e o resto fica comprimido), então o documento 4 sobe na ponderada para o 2º lugar; no RRF, o documento 4 também sobe, mas só por posição (virou 1º no BM25). Ou seja, a ponderada é **mais sensível** a um valor extremo, porque usa a nota, e o RRF só usa a ordem: em ambos o documento 4 sobe, mas a distorção das demais notas só acontece na ponderada.

## 8.7 Reranking

**Básico.** `python reranking.py` imprime o prompt com 5 candidatos numerados e o pedido "Escolha os 2 trechos...", mais as três linhas `parse`. Mudando para `montar_prompt(PERGUNTA, CANDIDATOS, top_n=3)`, o texto passa a dizer "Escolha os 3 trechos" e o exemplo `[3, 1]` continua valendo como formato.

**Intermediário.** Entrada: 40 × 250 = 10.000 tokens.

| Opção | Conta | Custo |
| --- | --- | --- |
| Haiku 5.5 | (10.000 × 0,10 + 120 × 0,50) / 1.000.000 = (1.000 + 60) / 1.000.000 | ≈ US$ 0,00106 |
| Voyage `rerank-2.5` | 10.000 × 0,05 / 1.000.000 | ≈ US$ 0,0005 |

O reranker da Voyage sai pela metade do preço do Haiku aqui, sem custo de saída. O Haiku só compensa se você quiser evitar uma segunda conta e fornecedor.

**Desafio.**

```python
def reordenar(indices_modelo, n_candidatos, top_n):
    saida = []
    for i in indices_modelo:                      # primeiro, a escolha do modelo, validada e sem repetição
        if 0 <= i < n_candidatos and i not in saida:
            saida.append(i)
    saida = saida[:top_n]
    for i in range(n_candidatos):                 # depois, completa com os que faltam, na ordem original
        if len(saida) >= top_n:
            break
        if i not in saida:
            saida.append(i)
    return saida

print(reordenar([3, 1], 5, 4))      # [3, 1, 0, 2]
print(reordenar([], 5, 3))          # [0, 1, 2]
print(reordenar([9, 2, 2], 5, 2))   # [2, 0]
```

## 8.8 Contextual Retrieval

**Básico.** `custo_documento(20000, 60)` devolve **US$ 0,01838**. À mão (em unidades de "US$ por milhão"): escrita 20.000 × 0,125 = 2.500; leituras 59 × 20.000 × 0,01 = 11.800; entrada nova 60 × 380 × 0,10 = 2.280; saída 60 × 60 × 0,50 = 1.800; total 18.380, ou US$ 0,01838. Sem cache, `custo_sem_cache(20000, 60)` seria 60 × 20.380 × 0,10 + 1.800 = 124.080, ou US$ 0,124: o cache economiza 85%.

**Intermediário.** Em unidades do preço de entrada por token do documento: com cache, $`1{,}25 + 0{,}1\,(n-1)`$; sem cache, $`n`$. O cache se paga quando

$$
1{,}25 + 0{,}1\,(n - 1) < n \;\Rightarrow\; 1{,}15 < 0{,}9\,n \;\Rightarrow\; n > 1{,}28
$$

Ou seja, a partir de **2 chunks** o cache já vale a pena (com 1 chunk, ele custa 25% a mais). Em 2 chunks: 1,35 contra 2. (Desconsiderando o chunk e a saída, que são iguais nos dois casos.)

**Desafio.** Resposta pessoal (custo menor que US$ 0,001 com a ata de exemplo, com `--api`). Um prompt melhor: *"...Escreva o contexto em uma frase: número da reunião, data, seção (A, B, C ou D) e o assunto do parágrafo. Responda somente com o contexto."* Compare: o prompt original tende a gerar "Este trecho trata da decisão sobre a Selic" (genérico); o novo gera "Ata da 283ª reunião do Copom (8-9/12/2026), seção D (decisão): o Comitê decide a taxa Selic", que contém termos buscáveis (283, seção D). Meça com `avaliar.py` antes de concluir.

## 8.9 Agentic RAG

**Básico.** Saída esperada: `buscas: 1 | tokens: 1010 entrada, 70 saída | custo: US$ 0.000136`. `buscar_atas("inflação de serviços")` devolve o trecho `[3]` ("A inflação de serviços segue pressionada pelo mercado de trabalho aquecido."): ele compartilha "inflacao" e "servicos" com a consulta, as palavras raras da base, e por isso pontua mais.

**Intermediário.** $`E = 430\,n + 950\,n(n-1)/2`$:

| n | Entrada (tokens) | Custo da entrada (US$) |
| --- | --- | --- |
| 1 | 430 | 0,000043 |
| 2 | 1.810 | 0,000181 |
| 3 | 4.140 | 0,000414 |
| 4 | 7.420 | 0,000742 |
| 5 | 11.650 | 0,001165 |

O custo de entrada passa de US$ 0,001 em **n = 5**. Dobrar as voltas de 3 para 6 quadruplica a entrada (de 4.140 para 16.830).

**Desafio.**

```python
def buscar_atas(consulta, quantidade=3, reuniao=None):
    candidatos = [i for i, t in enumerate(TRECHOS) if not reuniao or reuniao.lower() in t.lower()]
    if not candidatos:
        return "Nenhum trecho encontrado."
    pontos = bm25(consulta, [TRECHOS[i] for i in candidatos])
    ordem = [j for j in ranking(pontos)[: min(max(quantidade, 1), 5)] if pontos[j] > 0]
    if not ordem:
        return "Nenhum trecho encontrado."
    return "\n".join(f"[{candidatos[j]}] {TRECHOS[candidatos[j]]}" for j in ordem)
```

E, em `FERRAMENTAS`, a propriedade `"reuniao": {"type": "string", "description": "Texto que a reunião deve conter, como 'março 2026'. Opcional."}`. O `if not candidatos` evita uma divisão por zero no BM25 quando o filtro não casa com nada. Com a pergunta de comparação, o modelo costuma fazer **2 buscas** (uma por reunião, com o filtro), cada uma devolvendo um trecho só, o que reduz o `r` e o custo; sem o filtro, ele tende a trazer 3 trechos por busca. Meça `buscas` e o custo nos dois casos.

## 8.10 Avaliação de RAG

**Básico.** Lista `c3, c1, c8, c2`; relevantes `c1, c2`.

| Métrica | Conta | Valor |
| --- | --- | --- |
| recall@1 | topo {c3}: 0 dos 2 | 0 |
| recall@2 | topo {c3, c1}: 1 dos 2 | 0,5 |
| recall@4 | topo {c3, c1, c8, c2}: 2 dos 2 | 1,0 |
| RR | primeiro relevante (c1) na posição 2 | 0,5 |

**Intermediário.** A: MRR = 0,458 e recall@5 = 0,75 (do capítulo). B: só a pergunta 1 muda, para `c2, c7, c9, c1, c4`: RR passa de 0,5 para 1. MRR de B: $`(1 + 0{,}333 + 0 + 1)/4 = 0{,}583`$. O recall@5 de B continua 0,75, porque o conjunto do topo 5 da pergunta 1 não mudou. **MRR mudou; recall@5 não.** Moral: o MRR enxerga a ordem, e é o que o reranking melhora.

**Desafio.** Resposta pessoal. Roteiro: `python indexar.py falso`, `python listar_chunks.py falso 283`, escreva as 6 perguntas em `perguntas.json` com as suas palavras e os ids, rode `python avaliar.py falso`. Com a ata de exemplo (14 chunks) o recall@5 tende a 1,0 em tudo, o que mostra por que o gabarito precisa ser difícil. Para o juiz, mude `RESPOSTA` em `juiz.py` para uma frase fiel (só o que está no trecho) e para uma com afirmação inventada: o esperado é fidelidade perto de 1,0 na primeira e perto de 0,5 (ou menos) na segunda, a US$ 0,00004 por julgamento. Se o juiz der a mesma nota às duas, o prompt precisa de rubrica mais estrita.

## 8.11 Projeto: RAG sobre as atas do Copom

**Básico.** Com a ata de exemplo: 14 chunks e cerca de 510 tokens indexados (a ata tem 2.250 caracteres, ~562 tokens com o cabeçalho). Custo dos contextos pela função do capítulo 8.8: `custo_documento(562, 14, tokens_chunk=36)` dá **US$ 0,00073** (com o cache acima de 512 tokens, que aqui é por pouco); sem cache seria US$ 0,00137. É centavos de centavo, mas lembre que 562 tokens estão perto do mínimo de 512 do cache.

**Intermediário.** Modelo da tabela (os números são os **seus**; os abaixo são só o formato):

| Índice | Busca | recall@5 | MRR |
| --- | --- | --- | --- |
| `falso` | vetores / bm25 / híbrida | ... | ... |
| `local` | vetores / bm25 / híbrida | ... | ... |
| `local_ctx` | vetores / bm25 / híbrida | ... | ... |

As 5 linhas de conclusão devem dizer: (1) qual índice e qual busca venceram; (2) se o contexto ajudou mais o vetor ou o BM25; (3) quanto custou (`custo dos contextos nesta execução`); (4) uma pergunta que ainda falha e por quê; (5) o próximo ajuste que você testaria (chunk menor, reranking). Com 20 perguntas, diferenças menores que 0,05 estão dentro do ruído (erro padrão perto de 0,1).

**Desafio.** Em `perguntar.py`, troque `busca_hibrida(colecao, pergunta, backend)[:K]` por `ids = busca_hibrida(colecao, pergunta, backend, n=20)` seguido de um reranking com o `montar_prompt` e o `ler_ranking` do 8.7 (chamada ao Haiku 5.5, `thinking={"type": "disabled"}`, `max_tokens=100`) e use `[ids[i] for i in ordem][:K]`. Para medir, replique no `avaliar.py` a função de busca "híbrida + rerank" e compare recall@5 e MRR. Custo: 20 candidatos de 300 tokens = 6.100 tokens de entrada e ~20 de saída, (610 + 10)/1.000.000 ≈ US$ 0,00062 por pergunta, mais ou menos o dobro da resposta (US$ 0,00034). Defenda com a diferença em MRR: se o MRR sobe pouco (digamos, menos de 0,05) e o custo dobra, não vale; se o recall@5 sobe 10 pontos, vale.
