# Exercícios do módulo 3. Como um LLM funciona

Nenhum exercício deste módulo usa API nem chave. Eles usam contas à mão, planilha, o PowerShell, o chat do Claude.ai e, onde indicado, o Claude Code pelo plano. As soluções comentadas estão em `solucoes.md`. Entregue as respostas num arquivo `meu-modulo-3.md` na pasta `C:\Users\gusta\cursos\curso-ia\exercicios\m03\`, mostrando as contas.

## Arquivos de apoio

| Arquivo | Para que serve | Capítulo |
| --- | --- | --- |
| `texto-pt.txt`, `texto-en.txt` | Dois parágrafos equivalentes (português e inglês) para estimar tokens | 3.2 |
| `estimar-tokens.ps1` | Estima tokens a partir da contagem de palavras | 3.2 |
| `calculadora-custo.ps1` | Calcula o custo de uma tarefa por modelo, com batch e degrau do Haiku 5.5 | 3.8 |
| `calculadora-m03.xlsx` | Planilha com abas `softmax`, `preferencia`, `contexto`, `precos`, `custo` e `esforco` | 3.3, 3.4, 3.5, 3.7, 3.8 |
| `ata-ficticia-1.txt`, `ata-ficticia-2.txt` | Atas inventadas (não são documentos reais do Banco Central) para o projeto do Claude.ai | 3.10 |

## Lista de exercícios

| Capítulo | Nível | O que fazer | O que entregar |
| --- | --- | --- | --- |
| 3.1 | Básico | Calcular P(ficou \| Selic) e a perda no corpus de 10 frases | Probabilidade e perda |
| 3.1 | Intermediário | Recalcular com duas frases a mais | Tabela nova e comentário |
| 3.1 | Desafio | Comparar perdas médias de dois modelos | Duas médias e conclusão |
| 3.2 | Básico | Estimar tokens de 500 palavras em português | Um número com a conta |
| 3.2 | Intermediário | Estimar tokens e custo de uma ata em português e em inglês | Tabela com as contas |
| 3.2 | Desafio | Medir tokens com `/context` no Claude Code e calcular a razão PT/EN | Razão medida e explicação |
| 3.3 | Básico | Calcular a entrada total de 20 turnos | Um número com a fórmula |
| 3.3 | Intermediário | Quantas atas cabem em 300 mil tokens e custo | Número de atas e custo |
| 3.3 | Desafio | Achar o turno em que a requisição passa de 100 mil tokens | Turno e conta |
| 3.4 | Básico | Softmax dos logits (2, 1, 0) com T = 1 | Três probabilidades |
| 3.4 | Intermediário | Softmax com T = 0,5 e T = 2 | Tabela e explicação |
| 3.4 | Desafio | Top-p = 0,8 e por que não reproduzir no Sonnet 5.5 | Contas e três frases |
| 3.5 | Básico | Associar etapas de treino a objetivos e dados | Tabela de três linhas |
| 3.5 | Intermediário | P(A preferida a B) com notas 2,0 e 0,5 e perda | Duas contas |
| 3.5 | Desafio | Explicar a bajulação na analogia do estagiário | Um parágrafo |
| 3.6 | Básico | P(tudo certo) para 5 afirmações com q = 0,9 | Um número |
| 3.6 | Intermediário | q mínimo para 90% de chance com 20 afirmações | Conta com logaritmo |
| 3.6 | Desafio | Prompt anti-alucinação testado com um parágrafo inventado | Prompt e resultado |
| 3.7 | Básico | Custo de saída com pensamento (Haiku 5.5) | Um número |
| 3.7 | Intermediário | Comparar Haiku, Sonnet e Opus numa tarefa | Tabela e razão |
| 3.7 | Desafio | Plano de teste para classificar 1.000 trechos | Plano e custo da amostra |
| 3.8 | Básico | Custo de 1.000 requisições no Haiku 5.5 | Um número |
| 3.8 | Intermediário | 5.000 trechos no Haiku e no Sonnet, com e sem batch | Tabela e conclusão |
| 3.8 | Desafio | Prompt de 140 mil tokens: inteiro, dividido e com cache | Três custos e discussão |
| 3.9 | Básico | Razão de preços Opus 5.5 e Haiku 5.5 | Duas razões |
| 3.9 | Intermediário | Fração de parâmetros ativos de dois modelos | Duas frações |
| 3.9 | Desafio | Pesquisar um modelo novo numa fonte oficial | Fonte, data e duas frases |
| 3.10 | Básico | Tokens de um projeto com 8 atas | Um número |
| 3.10 | Intermediário | Escrever instruções de projeto | Texto das instruções |
| 3.10 | Desafio | Projetar um projeto para uma disciplina | Plano com estimativa |

As seções dos capítulos estão em `partes/m03/3.X.md` e, depois da montagem, na `APOSTILA.md` (título `## 3.X`, seção "### Exercícios").
