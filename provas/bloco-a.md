# Prova do bloco A: Fundação

Módulos 0 (Preparando o computador), 1 (Terminal) e 2 (Git e GitHub).

| Parte | Formato | Pontos | Tempo sugerido |
| --- | --- | --- | --- |
| 1. Objetivas | 15 questões no modo prova do site | 40 | 30 min |
| 2. Discursivas | 3 questões, respostas num arquivo | 30 | 30 min |
| 3. Práticas | 2 tarefas no seu computador | 30 | 30 min |
| Total | | 100 | 90 min |

**Aprovação: 70 pontos.** Sem consulta à apostila durante a prova. Pode usar o `Get-Help` do PowerShell e o `git help`, como usaria no trabalho.

O gabarito fica em `provas/gabaritos/`. Código de honra: abra só depois de entregar.

## Como entregar

1. Crie a pasta `C:\Users\<você>\cursos\provas\bloco-a`.
2. Faça a parte 1 no site: menu **Modo prova** → **Prova do bloco A**. Anote a nota e as questões que errou num arquivo `objetivas.txt` dentro da pasta.
3. Escreva as respostas da parte 2 em `discursivas.md`, na mesma pasta.
4. Faça a parte 3 seguindo as instruções de cada tarefa.
5. No Claude Code, dentro da pasta do curso, peça: `use o subagente corretor para corrigir a minha prova do bloco A, que está em C:\Users\<você>\cursos\provas\bloco-a`.

## Parte 1. Objetivas (40 pontos)

As 15 questões estão no modo prova do site, com cronômetro de 30 minutos. Cada questão vale 40 ÷ 15 ≈ 2,67 pontos.

## Parte 2. Discursivas (30 pontos, 10 cada)

Responda em 5 a 10 linhas cada. Use exemplos.

**D1. (PATH, capítulos 0.3 e 1.5)** Um colega instalou o Python 3.14 e o Anaconda. Quando ele digita `python`, roda o Python do Anaconda, mas ele queria o 3.14. Explique por que isso acontece, como ele descobre qual `python` está rodando (cite os comandos) e duas formas de resolver sem desinstalar nada.

**D2. (Git, capítulos 2.1, 2.3 e 2.10)** Explique a diferença entre `git restore`, `git revert` e `git reset --hard`. Para cada um, dê uma situação real de uso num projeto de análise de dados do Banco Central e diga se ele é seguro depois de um `push`.

**D3. (Colaboração, capítulos 2.6, 2.8 e 2.9)** Você e uma colega mantêm um repositório com um relatório de inflação. Descreva, passo a passo, como você propõe uma mudança grande sem atrapalhar o trabalho dela: da criação da branch até o merge. Inclua duas mensagens de commit bem escritas que você usaria e diga o que torna cada uma boa.

## Parte 3. Práticas (30 pontos, 15 cada)

**P1. Terminal (capítulos 1.2 a 1.4).** Só com o PowerShell (sem o Explorador de Arquivos):

1. Dentro de `provas\bloco-a`, crie a pasta `projeto-copom` com as subpastas `dados`, `atas` e `relatorios`.
2. Em `dados`, crie `selic.csv` com um cabeçalho `data,meta_selic` e três linhas de dados (valores reais ou inventados, mas no formato certo).
3. Em `atas`, crie três arquivos de texto, `ata-270.txt`, `ata-271.txt` e `ata-272.txt`, cada um com uma frase. Pelo menos um deles precisa conter a palavra `inflação`.
4. Copie `selic.csv` para `relatorios` com o nome `selic-backup.csv`.
5. Gere `relatorios\busca.txt` com o resultado de uma busca pela palavra `inflação` em todas as atas (dica: `Select-String` e o operador `>`).
6. Salve em `comandos.txt`, na pasta `bloco-a`, todos os comandos que você usou, na ordem (dica: `Get-History`).

**P2. Git e GitHub (capítulos 2.2 a 2.11).**

1. Transforme `projeto-copom` num repositório Git.
2. Crie um `.gitignore` que ignore arquivos `.env` e a pasta `rascunhos/`. Crie um `.env` com `CHAVE=teste` e confirme com `git status` que ele não aparece.
3. Faça pelo menos 3 commits com mensagens no padrão Conventional Commits.
4. Crie a branch `analise-ipca`, faça nela um commit que adiciona `relatorios\ipca.md` e junte na `main` com merge.
5. Crie a tag anotada `v1.0` com a mensagem `Primeira entrega`.
6. Publique no seu GitHub como repositório público `prova-a-copom`, com a tag. Coloque o link em `objetivas.txt`.
