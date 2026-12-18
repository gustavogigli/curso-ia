# Exercícios do módulo 9: Qualidade, segurança e produção

Cada capítulo tem três exercícios (básico, intermediário, desafio). Os arquivos iniciais ficam na pasta do capítulo (`9.1` a `9.8`); as soluções comentadas estão em [`solucoes.md`](solucoes.md). Trabalhe em `~\cursos\evals` (capítulos 9.1 a 9.7) e `~\cursos\app-copom` (9.8), com o ambiente virtual ativado.

Custos: os exercícios sem marca de custo rodam sem chave (US$ 0). Os que chamam a API usam o Haiku 5.5 e mostram a conta.

| Cap. | Arquivos | Exercício | O que entregar | Custo |
| --- | --- | --- | --- | --- |
| 9.1 | `estatistica_evals.py`, `resultados_exemplo.csv` | 1. IC de Wald e Wilson para 45/50. 2. McNemar com b = 12 e c = 4 (100 perguntas). 3. Tamanho de amostra e custo de um eval Haiku contra Sonnet | As contas escritas e a saída do script | US$ 0 |
| 9.2 | `rodar_eval.py`, `calibrar_juiz.py`, `juiz_posicao.py`, `perguntas_copom.jsonl`, `pares_resumos.jsonl` | 1. Explicar os 7 erros da linha de base. 2. Acrescentar 10 casos próprios e rodar com o Haiku. 3. Corrigir os 5 pares às cegas, rodar o juiz, melhorar a rubrica | Frases dos erros; o `.jsonl` ampliado e o acerto com Wilson; a concordância antes e depois da rubrica | 2: cerca de US$ 0,001; 3: cerca de US$ 0,004 |
| 9.3 | `registro.py`, `resumir_log.py`, `log_exemplo.jsonl` | 1. Ler o resumo do log. 2. Opção `--por-dia` com alerta. 3. `trace_id` e custo por requisição | Respostas; script alterado; script de trace | US$ 0 |
| 9.4 | `resumidor_injecao.py`, releases de teste | 1. Tabela dos 6 cenários. 2. 5 variantes do ataque e ASR com Wilson. 3. Documento envenenado para o RAG e controles | Tabela; ASR de cada versão; texto com os controles | 2: cerca de US$ 0,002 |
| 9.5 | `defesas.py`, `teste_defesas.py`, `triagem_injecao.py`, `simulacao_ataque.py` | 1. Ferramentas mínimas e tríade letal. 2. Ferramenta `consultar_cotacao` com 4 testes. 3. Medir o classificador com 10 textos | Lista; testes passando; sensibilidade e falso alarme com Wilson | 3: cerca de US$ 0,003 |
| 9.6 | `anonimizar.py`, `k_anonimato.py`, `resumir_anonimo.py` | 1. Finalidade e necessidade em frases. 2. CEP e data de nascimento no anonimizador. 3. k-anonimato de 20 clientes e página sobre modelo local | Frases; código e 3 asserts; tabela de k e a página | US$ 0 |
| 9.7 | `simulador_custo.py` | 1. Conta à mão de 1.000 classificações. 2. Ponto em que o cache deixa de compensar. 3. Cascata Haiku para Sonnet | Contas e saídas do simulador; critérios de escalonamento | US$ 0 |
| 9.8 | `resumo.py`, `app_copom.py`, `app_gradio.py`, `teste_app.py`, `requirements.txt` | 1. Quebrar o teste de propósito. 2. Seletor de modelo com custo estimado. 3. Publicar no Streamlit Community Cloud e atacar o app | Teste explicado; app alterado; link do app e relatório dos 5 testes hostis | 3: centavos |

Depois do módulo, faça o projeto de portfólio [08. Evals em finanças](../../portfolio/08-evals-financas.md).
