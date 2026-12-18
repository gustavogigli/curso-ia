# Exercícios do módulo 5. Prompt engineering e engenharia de contexto

Os exercícios rodam no chat do Claude.ai e no Claude Code (plano). Não usam API. Soluções comentadas em `solucoes.md`. Arquivos desta pasta: `casos-teste-modelo.csv` (12 frases do capítulo 5.9; as frases foram escritas para treino, não são citações de atas) e a pasta `biblioteca/` (capítulo 5.10).

| Capítulo | Exercício | O que entregar |
| --- | --- | --- |
| 5.1 Clareza | 1. Prompt vago e claro. 2. Regras em forma positiva. 3. Quatro versões do "analise o Focus" com nota | Tabela de comparação em Markdown |
| 5.2 Contexto e papel | 1. Papel de uma frase para explicar o IPCA. 2. Projeto "Renda variável". 3. Sistema em três tamanhos | Texto dos prompts e uma tabela de resultados |
| 5.3 Exemplos | 1. Acurácia zero-shot e few-shot. 2. 10 frases e 3 configurações. 3. Few-shot de extração `indicador;valor;unidade` | Tabela de acurácias |
| 5.4 Tags e formato | 1. Separar instruções e documento. 2. Comparar atas em 3 formatos. 3. `<analise>` e `<resposta>` para variações | Prompts e saídas |
| 5.5 Raciocínio | 1. Direto versus `<analise>`. 2. Três contas. 3. VPL com premissas | Tabela de acertos |
| 5.6 Encadeamento | 1. Cadeia de 3 etapas com outro Focus. 2. Prompt único versus cadeia. 3. Cadeia de 4 etapas para dois releases | Tabelas das etapas |
| 5.7 Documentos longos | 1. Com e sem citação. 2. Taxa de citações verificáveis. 3. Duas atas com `<documentos>` | Taxas e citações |
| 5.8 Engenharia de contexto | 1. Resumo de contexto. 2. Conta de 20 turnos. 3. Orçamento de contexto | Resumo, conta e tabela |
| 5.9 Testar prompts | 1. Acurácia de 3 versões. 2. 8 casos novos e erro-padrão. 3. Extração com intervalo de 95% | `casos-teste.csv`, `prompts-v1-v2-v3.md`, `resultados.md` |
| 5.10 Biblioteca | 1. Fichas 01 e 04. 2. Ficha 03 três vezes. 3. Ficha 05 própria publicada no GitHub | Pasta `biblioteca/` no seu repositório |

Para entregar: commit no Git de cada exercício, com mensagem no padrão `docs(m05): ...`.
