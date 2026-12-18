# Exercícios do módulo 8: RAG e embeddings

Os exercícios sem API custam zero. Os que chamam a API usam o `claude-haiku-5-5` e mostram a conta do custo; o módulo inteiro, com o projeto do 8.11 e tudo ligado, fica perto de US$ 0,10. Soluções comentadas em [`solucoes.md`](solucoes.md). Projeto de trabalho: `~\cursos\api-claude\rag` (pasta criada no 8.1, com o ambiente virtual do 6.4 na pasta de cima).

| Cap. | Seção | Exercícios | O que entregar | Arquivos |
| --- | --- | --- | --- | --- |
| 8.1 | [Exercícios do 8.1](../../APOSTILA.md) | Novo trecho fictício; conta com 12 atas; citar o `id` | Saída do programa e a conta | `8.1/mini_rag.py` |
| 8.2 | [Exercícios do 8.2](../../APOSTILA.md) | Cosseno à mão; cosseno e correlação de Pearson; `mais_parecidos` | Contas e código | `8.2/cosseno.py` |
| 8.3 | [Exercícios do 8.3](../../APOSTILA.md) | Cosseno com o embedding falso; espaço e custo de 50 milhões de tokens; modelo real contra o falso | Tabela e conclusões | `8.3/embedding_falso.py`, `embeddings_reais.py`, `custo_embeddings.py` |
| 8.4 | [Exercícios do 8.4](../../APOSTILA.md) | Número de chunks pela fórmula; regex de sentenças; corte por parágrafo numerado | Contas e código | `8.4/chunking.py` |
| 8.5 | [Exercícios do 8.5](../../APOSTILA.md) | `upsert` repetido; busca por "futebol"; busca com filtro opcional | Saídas e código | `8.5/chroma_basico.py`, `lance_basico.py`, `pgvector_exemplo.sql` |
| 8.6 | [Exercícios do 8.6](../../APOSTILA.md) | RRF à mão; BM25 de um termo; fusão ponderada contra RRF | Contas e código | `8.6/busca_hibrida.py` |
| 8.7 | [Exercícios do 8.7](../../APOSTILA.md) | Mudar `top_n`; custo de reranking; completar a lista do modelo | Contas e código | `8.7/reranking.py`, `cross_encoder.py` |
| 8.8 | [Exercícios do 8.8](../../APOSTILA.md) | Custo do cache; ponto de equilíbrio; prompt melhor para as atas | Contas e comparação de contextos | `8.8/contexto.py` |
| 8.9 | [Exercícios do 8.9](../../APOSTILA.md) | Teste local do agente; tabela de custo por voltas; filtro por reunião | Saída, tabela e código | `8.9/rag_agentico.py` |
| 8.10 | [Exercícios do 8.10](../../APOSTILA.md) | recall@k e RR à mão; comparar duas buscas; gabarito e juiz | Contas, gabarito e notas do juiz | `8.10/metricas.py`, `juiz.py` |
| 8.11 | [Exercícios do 8.11](../../APOSTILA.md) | Fluxo com a ata de exemplo; comparar `falso`, `local` e `local_ctx`; reranking no `perguntar.py` | Tabela de métricas e código | `8.11/` (`baixar_atas.py`, `indexar.py`, `perguntar.py`, `avaliar.py`, `rag_lib.py`, `listar_chunks.py`, `perguntas.json`, `ata_exemplo.json`) |

Cada pasta tem os scripts do capítulo, prontos para copiar para `~\cursos\api-claude\rag`. Os scripts dependem uns dos outros: `busca_hibrida.py` e `chroma_basico.py` precisam do `embedding_falso.py` (8.3); `rag_agentico.py` precisa do `busca_hibrida.py` (8.6); `juiz.py` precisa do `metricas.py` (8.10); o projeto do 8.11 precisa de `embedding_falso.py`, `busca_hibrida.py` e `contexto.py` (8.8). Só os scripts com `--api`, o `indexar.py --contexto` e o `perguntar.py --api` usam `ANTHROPIC_API_KEY` (6.2); o backend `voyage` usa `VOYAGE_API_KEY` (8.3).

Projeto de portfólio deste módulo: [Projeto 6, RAG sobre as atas do Copom](../../portfolio/06-rag-atas-copom.md).
