# Projeto 6. RAG sobre as atas do Copom

**Liberado após:** módulo 8 (capítulos 8.1 a 8.11). **Tempo:** 8 a 12 horas. **Custo:** cerca de US$ 0,10 no desenvolvimento inteiro, abaixo de US$ 1 mesmo errando algumas vezes.

## O que você vai construir

Um programa que baixa as 8 atas mais recentes do Copom da API pública do Banco Central, corta cada uma em parágrafos, indexa em um banco vetorial local (Chroma), e responde perguntas em português **citando o parágrafo de onde tirou cada afirmação** (`[ata 283, parágrafo 11]`). Tem busca híbrida (vetores mais BM25, fundidos por RRF), uma opção de Contextual Retrieval e, o mais importante, um **gabarito de 20 a 30 perguntas** que mede recall@5 e MRR de cada versão da busca. O ponto de partida é o projeto guiado do capítulo 8.11.

## O que isto mostra a um recrutador

- Que você entende RAG de ponta a ponta: chunking com metadados, embeddings, banco vetorial, busca híbrida, geração com citação.
- Que você **mede** em vez de achar: uma tabela com recall@5 e MRR antes e depois de cada melhoria, sobre um gabarito escrito por você.
- Que você controla custo (a conta de cada etapa no README) e oferece alternativa grátis (modelo de embeddings local).
- Que você trabalha com dados reais e públicos da economia brasileira, e documenta o que viu quando a fonte não bate com o esperado.

## Custo estimado, com a conta

Premissas: 8 atas de ~10.000 tokens (você mede ao baixar), ~33 chunks de ~300 tokens por ata (264 chunks), 30 perguntas. Modelo: `claude-haiku-5-5` (US$ 0,10 de entrada e US$ 0,50 de saída por milhão de tokens).

| Etapa | Conta | Custo (US$) |
| --- | --- | --- |
| Embeddings locais (`multilingual-e5-small`) | roda no seu PC | 0 |
| Contextos das 8 atas, com cache | 8 × 0,0067 | 0,054 |
| 30 respostas (1.900 tokens de entrada e 300 de saída) | 30 × (190 + 150) / 1.000 | 0,0102 |
| 30 julgamentos de fidelidade (opcional) | 30 × 0,00022 | 0,0066 |
| Reranking com LLM em 30 perguntas (opcional) | 30 × 0,00096 | 0,029 |
| **Total com tudo** | | **≈ 0,10** |

Só com o backend local e sem contexto, o projeto custa cerca de US$ 0,01. Defina o limite de gastos do Console em US$ 10 (capítulo 6.2) e acompanhe o campo `custo` que o programa imprime.

## Funcionalidades (do mínimo ao desejável)

| Nível | Funcionalidade | Capítulo de apoio |
| --- | --- | --- |
| Mínimo | Baixar 8 atas e salvar em `atas\ata_NNN.txt` | 6.1, 8.11 |
| Mínimo | Cortar por parágrafo numerado, com ata, seção e parágrafo como metadados | 8.4 |
| Mínimo | Indexar no Chroma com embeddings locais e perguntar com citação de fonte | 8.3, 8.5 |
| Bom | Busca híbrida (vetores + BM25 + RRF) | 8.6 |
| Bom | Gabarito de 20 perguntas e `avaliar.py` com recall@5 e MRR de três buscas | 8.10 |
| Bom | Resposta "não encontrei" quando as atas não trazem a informação | 8.1 |
| Desejável | Contextual Retrieval com cache e a comparação com e sem contexto | 8.8 |
| Desejável | Reranking (LLM ou cross-encoder) medido com o gabarito | 8.7 |
| Desejável | Fidelidade e relevância com LLM como juiz | 8.10 |
| Desejável | Modo agente: o modelo decide quantas buscas fazer | 8.9 |

## Passo a passo

1. Crie o repositório público `rag-atas-copom` no GitHub, vazio (capítulo 2.5), e clone em `~\cursos`:

```powershell
cd ~\cursos
git clone https://github.com/<seu-usuario>/rag-atas-copom.git
cd rag-atas-copom
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install chromadb httpx numpy anthropic
```

2. Crie o `.gitignore` e o `.env.example` antes de qualquer outra coisa (capítulo 6.3) e comite:

```powershell
@(".venv/", ".env", "__pycache__/", "atas/", "chroma_db/", "contextos.json") | Set-Content -Path .gitignore -Encoding ascii
Set-Content -Path .env.example -Value "ANTHROPIC_API_KEY=cole-sua-chave-aqui" -Encoding ascii
git add .gitignore .env.example
git commit -m "chore: ignora segredos, ambiente virtual e dados gerados"
```

3. Copie os arquivos do capítulo 8.11 e as dependências (8.3, 8.6 e 8.8) para a pasta, e comite em etapas: `feat: baixa atas do Copom`, `feat: chunking por paragrafo com metadados`, `feat: indexa no Chroma`.
4. Baixe as atas e confirme que a API respondeu com os campos esperados (capítulo 8.11, passo 4). Se os nomes dos campos forem outros, ajuste `baixar_atas.py` e anote a diferença no README.
5. Indexe com o modelo local (`python indexar.py local`) e faça cinco perguntas com `perguntar.py --api`. Confira cada citação no texto da ata.
6. Escreva o gabarito: 20 perguntas, **com as suas palavras**, e os ids relevantes (`python listar_chunks.py local`). Misture fatos exatos, conceitos e comparações. Comite `perguntas.json`.
7. Rode `python avaliar.py local` e guarde a tabela. Esta é a sua **linha de base**.
8. Uma melhoria por vez, medindo cada uma: `python indexar.py local --contexto` e `python avaliar.py local_ctx`; depois, se quiser, reranking. Para cada uma, registre a variação de recall@5 e MRR e o custo. Mantenha só o que ajuda.
9. Gere o `requirements.txt` (`pip freeze > requirements.txt`) e teste do zero em outra pasta, como um desconhecido faria: clone, venv novo, `pip install -r requirements.txt`, `python baixar_atas.py 8`, `python indexar.py local`, `python avaliar.py local`.
10. Escreva o README com o modelo abaixo, adicione um `LICENSE` (capítulo 2.4) e publique. Inclua a tabela de métricas e um exemplo de pergunta e resposta **com citação**, sem nenhuma chave visível.

## Estrutura do repositório

```text
rag-atas-copom/
  baixar_atas.py       # baixa as atas da API do Banco Central
  rag_lib.py           # chunking, embeddings, buscas (vetorial, BM25, híbrida)
  indexar.py           # gera embeddings e grava no Chroma
  perguntar.py         # busca, monta o prompt e chama o Haiku 5.5
  avaliar.py           # recall@5 e MRR de cada busca
  listar_chunks.py     # lista ids para montar o gabarito
  contexto.py          # Contextual Retrieval (opcional)
  busca_hibrida.py     # BM25 e RRF
  embedding_falso.py   # teste sem modelo
  perguntas.json       # o seu gabarito
  ata_exemplo.json     # resposta fictícia para testes sem internet
  requirements.txt
  .env.example
  .gitignore
  README.md
  LICENSE
```

As pastas `atas/`, `chroma_db/` e o arquivo `contextos.json` ficam fora do Git (são gerados), mas o README explica como recriá-los.

## README modelo

```markdown
# RAG sobre as atas do Copom

Pergunte em português às 8 atas mais recentes do Copom e receba respostas com citação do parágrafo.

## O problema
Atas têm milhares de palavras e mudam pouco de uma reunião para outra. Quero achar
"o que o Comitê disse sobre X" em segundos e conferir a fonte (custo por pergunta: cerca de US$ 0,0003).

## Como funciona
1. Baixa as atas da API pública do Banco Central e corta por parágrafo numerado.
2. Gera embeddings (`multilingual-e5-small`, local e grátis) e guarda no Chroma, com ata, seção e parágrafo.
3. Busca híbrida (vetores + BM25, fusão RRF) traz 5 trechos.
4. O `claude-haiku-5-5` responde só com os trechos e cita `[ata N, parágrafo P]`.
5. Um gabarito de 20 perguntas mede recall@5 e MRR.
Tecnologias: Python 3.14, Chroma, SDK `anthropic`.

## Resultados
| Busca | recall@5 | MRR |
| --- | --- | --- |
| vetores | ... | ... |
| BM25 | ... | ... |
| híbrida | ... | ... |
| híbrida + contexto | ... | ... |
(sobre 20 perguntas escritas por mim; contexto custou US$ 0,05 uma vez)

## Como rodar
(passo a passo testado no Windows: clonar, venv, pip install -r requirements.txt,
 python baixar_atas.py 8, python indexar.py local, python perguntar.py local "..." --api)
Custo estimado: US$ 0,01 só com embeddings locais; US$ 0,10 com contexto, juiz e reranking.

## O que aprendi
(3 a 5 linhas: o que mais mexeu nas métricas, uma pergunta que ainda falha e por quê, um erro que você enfrentou)
```

## Critérios de pronto

- [ ] Um desconhecido consegue rodar seguindo só o README, no Windows, com as atas reais.
- [ ] Nenhuma chave no repositório: confira com `git log -p | Select-String "sk-ant"` (não pode aparecer nada).
- [ ] `.env.example` presente; `.env`, `atas/`, `chroma_db/` e `contextos.json` ignorados.
- [ ] Cada resposta cita ata e parágrafo, e você conferiu pelo menos 5 citações no texto.
- [ ] O programa diz "não encontrei" para uma pergunta fora das atas.
- [ ] Gabarito de pelo menos 20 perguntas, com palavras suas, e tabela de recall@5 e MRR de pelo menos três buscas no README.
- [ ] Pelo menos uma melhoria (contexto ou reranking) medida, com o custo anotado, mantida ou descartada com justificativa.
- [ ] Custo por pergunta e custo total estimados no README.
- [ ] Pelo menos 8 commits no padrão Conventional Commits.
- [ ] README com as quatro partes do [padrão](README.md#o-readme-de-todo-projeto).

## Para ir além

- [Contextual Retrieval, da Anthropic](https://www.anthropic.com/news/contextual-retrieval)
- [Documentos do Copom no portal de dados abertos do Banco Central](https://dadosabertos.bcb.gov.br/dataset/atas-comunicados-copom)
- [Tool use na documentação da Anthropic](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
