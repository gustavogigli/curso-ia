# Gabarito da prova do bloco A

As respostas das objetivas, com explicação, estão em `bloco-a.json` (o hub usa esse arquivo na parte objetiva). Este arquivo traz a rubrica das partes 2 e 3 para o subagente corretor.

## Parte 2. Discursivas

**D1 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| Explica que o Windows percorre o PATH na ordem e roda o primeiro `python` que encontra; a pasta do Anaconda está antes da do 3.14 | 3 |
| Cita como descobrir: `Get-Command python -All` (ou `where.exe python`) e `python --version` | 3 |
| Dá duas soluções sem desinstalar, entre: usar o lançador `py` (`py -3.14`); reordenar o PATH do usuário pelas Configurações; tirar o Anaconda do PATH e usar o Anaconda Prompt para ele; chamar pelo caminho completo | 4 (2 cada) |

**D2 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| `git restore`: descarta mudanças não commitadas na pasta de trabalho (ou tira do staging com `--staged`); exemplo plausível; não mexe no histórico | 3 |
| `git revert`: cria um commit novo que desfaz um commit anterior; exemplo plausível; **seguro** depois do push | 3 |
| `git reset --hard`: move a branch para um commit anterior e apaga as mudanças locais; exemplo plausível; **perigoso** depois do push (reescreve histórico compartilhado) | 3 |
| Menciona o `git reflog` como rede de segurança ou alerta que mudanças não commitadas perdidas no `--hard` não voltam | 1 |

**D3 (10 pontos)**

| Critério | Pontos |
| --- | --- |
| Atualiza a `main` (`git pull`) e cria uma branch (`git switch -c ...`) | 2 |
| Commits pequenos na branch, `git push -u origin <branch>` | 2 |
| Abre um pull request, pede revisão, responde comentários | 2 |
| Merge do PR (e apagar a branch depois) | 1 |
| Duas mensagens no padrão Conventional Commits, com tipo, assunto curto no imperativo e justificativa de por que são boas | 3 |

## Parte 3. Práticas

**P1 (15 pontos).** O corretor confere a estrutura com `Get-ChildItem -Recurse` e lê os arquivos.

| Item | Pontos |
| --- | --- |
| Pastas `projeto-copom\dados`, `atas`, `relatorios` | 2 |
| `selic.csv` com cabeçalho `data,meta_selic` e 3 linhas no formato certo | 3 |
| Três atas com os nomes pedidos, ao menos uma com `inflação` | 2 |
| `relatorios\selic-backup.csv` idêntico ao original | 2 |
| `relatorios\busca.txt` com o resultado do `Select-String` (linhas com `inflação`) | 3 |
| `comandos.txt` com os comandos na ordem, usando só PowerShell | 3 |

Uma solução de referência:

```powershell
cd ~\cursos\provas\bloco-a
mkdir projeto-copom\dados, projeto-copom\atas, projeto-copom\relatorios
Set-Content projeto-copom\dados\selic.csv "data,meta_selic", "2025-06-18,15.00", "2025-07-30,15.00", "2025-09-17,15.00"
Set-Content projeto-copom\atas\ata-270.txt "O Comitê avaliou a inflação corrente."
Set-Content projeto-copom\atas\ata-271.txt "A atividade econômica segue moderada."
Set-Content projeto-copom\atas\ata-272.txt "As expectativas de inflação seguem desancoradas."
Copy-Item projeto-copom\dados\selic.csv projeto-copom\relatorios\selic-backup.csv
Select-String -Path projeto-copom\atas\*.txt -Pattern "inflação" > projeto-copom\relatorios\busca.txt
Get-History | ForEach-Object CommandLine > comandos.txt
```

**P2 (15 pontos).** O corretor roda `git log --oneline --graph --all`, `git tag -n`, `git status`, `git check-ignore -v .env` e abre o link do GitHub.

| Item | Pontos |
| --- | --- |
| Repositório iniciado em `projeto-copom` | 1 |
| `.gitignore` com `.env` e `rascunhos/`; `.env` não rastreado | 3 |
| 3 ou mais commits em Conventional Commits (tipo, assunto curto, imperativo) | 3 |
| Branch `analise-ipca` com commit de `relatorios/ipca.md`, juntada na `main` | 3 |
| Tag anotada `v1.0` com a mensagem `Primeira entrega` | 2 |
| Repositório público `prova-a-copom` no GitHub com a `main` e a tag | 3 |

Erros comuns a explicar: `.env` commitado antes do `.gitignore` (precisa de `git rm --cached .env`); tag leve em vez de anotada (`git tag v1.0` sem `-a`); esquecer `git push --tags`.
