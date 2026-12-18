# Soluções do Módulo 2. Git e GitHub

Soluções comentadas dos exercícios dos capítulos 2.1 a 2.13. Os hashes, datas e contagens que dependem do seu histórico serão diferentes; o que importa é o formato da saída e o raciocínio. Onde a saída do Git aparece em inglês, o seu Git pode mostrá-la em português.

---

## 2.1 Controle de versão

### Básico: Git × GitHub em três frases

Resposta possível:

1. O Git é um programa instalado no meu computador que guarda o histórico de versões de uma pasta e funciona sem internet.
2. O GitHub é um site que hospeda cópias de repositórios Git na internet e acrescenta ferramentas de colaboração, como issues e pull requests.
3. Posso usar o Git sem o GitHub, mas o GitHub não existe sem o Git.

### Intermediário: contar os commits do curso

```powershell
Set-Location $HOME\cursos\curso-ia
(git log --oneline).Count
```

`git log --oneline` devolve uma linha por commit; no PowerShell, a saída vira uma lista de textos, e `.Count` conta os itens. A saída é um número, por exemplo:

```text
57
```

Guarde o valor: no capítulo 2.5, o número de commits mostrado no GitHub deve ser o mesmo.

### Desafio: cópias do TCC × Git

Hipótese: só a pasta `texto/` (2 MB) muda por semana; os PDFs (248 MB) nunca mudam; sem compressão.

- Cópias: $`16 \times 250 = 4.000`$ MB.
- Git: a primeira versão inteira mais 15 versões de `texto/`: $`250 + 15 \times 2 = 280`$ MB.

O Git usa cerca de 7% do espaço das cópias ($`280 / 4.000 = 0{,}07`$). Com compressão, o texto ocuparia ainda menos.

---

## 2.2 Configuração inicial

### Básico: conferir o e-mail

```powershell
git config --global user.email
```

Saída esperada:

```text
12345678+seu-usuario@users.noreply.github.com
```

Por que importa: em repositório público, qualquer pessoa lê o e-mail de cada commit (`git log` mostra). Com o `noreply`, o GitHub liga os commits à sua conta sem expor o seu e-mail pessoal a robôs de spam.

### Intermediário: ler o `.gitconfig`

```powershell
code $HOME\.gitconfig
```

Conteúdo esperado:

```text
[user]
	name = Gustavo Silva
	email = 12345678+seu-usuario@users.noreply.github.com
[init]
	defaultBranch = main
[core]
	editor = code --wait
	autocrlf = true
[pull]
	rebase = false
```

| Linha | Comando que a criou |
| --- | --- |
| `name` | `git config --global user.name "..."` (2.2) |
| `email` | `git config --global user.email "..."` (2.2) |
| `defaultBranch` | `git config --global init.defaultBranch main` (2.2) |
| `editor` | `git config --global core.editor "code --wait"` (2.2) |
| `autocrlf` | `git config --global core.autocrlf true` (2.2) |
| `[pull] rebase` | `git config --global pull.rebase false` (2.5), se você já chegou lá |

### Desafio: 5.000 linhas, LF × CRLF

- Sem `core.autocrlf`: todas as 5.000 linhas passam de LF para CRLF, e o Git vê todas como alteradas. O `git diff` mostra 5.000 linhas removidas e 5.000 adicionadas.
- Com `core.autocrlf true`: o Git converte para LF ao comparar e guardar, então só a linha que você mudou aparece (1 remoção e 1 inserção).
- Bytes a mais no disco: 1 byte (o CR) por linha, $`5.000 \times 1 = 5.000`$ bytes, cerca de 4,9 KiB.

---

## 2.3 Primeiro repositório

### Básico: IPCA de março

No VS Code, acrescente ao fim de `relatorio-inflacao.md` a linha `O IPCA de março de 2024 foi de 0,16%.` (com Enter no fim) e salve.

```powershell
Set-Location $HOME\treino-git\relatorio-ipca
git diff
git add relatorio-inflacao.md
git commit -m "docs: adiciona IPCA de março"
git log --oneline
```

Saída esperada do log (hashes diferentes):

```text
a7c3e01 docs: adiciona IPCA de março
e4bb978 docs: cita a fonte e inclui abril
e8e7fa8 docs: adiciona IPCA de fevereiro
1dc1184 docs: cria relatório e dados do IPCA
```

### Intermediário: dois commits separados

```powershell
Add-Content -Path dados-ipca.csv -Value '2024-05,0.46'
# no VS Code: acrescente uma frase ao relatorio-inflacao.md e salve
git add dados-ipca.csv
git commit -m "feat(dados): inclui IPCA de maio"
git add relatorio-inflacao.md
git commit -m "docs: comenta a alta de fevereiro"
git show --stat HEAD~1
git show --stat HEAD
```

O segredo é o `git add` de um arquivo por vez. Cada `git show --stat` lista um arquivo só:

```text
 dados-ipca.csv | 1 +
 1 file changed, 1 insertion(+)
```

```text
 relatorio-inflacao.md | 1 +
 1 file changed, 1 insertion(+)
```

Se você fez o exercício 1 da 2.6 depois, a linha de maio pode aparecer duas vezes no CSV; apague a duplicata e faça um commit `fix(dados): remove linha duplicada`.

### Desafio: bits e colisões

- Bits: cada caractere hexadecimal carrega 4 bits; $`40 \times 4 = 160`$ bits.
- Hashes curtos de 8 caracteres: $`16^{8} = 4.294.967.296`$.
- Colisão com $`n = 5.000`$, usando $`P \approx n(n-1)/(2N)`$:
  - 7 caracteres: $`5.000 \times 4.999 / (2 \times 268.435.456) = 24.995.000 / 536.870.912 \approx 0{,}0466`$, ou 4,7%.
  - 8 caracteres: $`24.995.000 / 8.589.934.592 \approx 0{,}0029`$, ou 0,29%.

Um caractere a mais divide a chance por 16. É por isso que o Git aumenta o hash curto em repositórios grandes.

---

## 2.4 .gitignore e README

### Básico: ignorar só `notas-pessoais.txt`

```powershell
Set-Content -Path notas-pessoais.txt -Value 'lembretes'
Add-Content -Path .gitignore -Value 'notas-pessoais.txt'
git check-ignore -v notas-pessoais.txt
```

Saída esperada (o número da linha depende do seu `.gitignore`; com o arquivo do capítulo, é a 14):

```text
.gitignore:14:notas-pessoais.txt	notas-pessoais.txt
```

O padrão é o nome exato, então outros `.txt` continuam visíveis. `*.txt` ignoraria todos. Faça commit do `.gitignore`: `git commit -am "chore: ignora notas pessoais"`.

### Intermediário: tirar `segredo.env` do rastreamento

```powershell
Set-Content -Path segredo.env -Value 'CHAVE_API=falsa'
git add segredo.env
git commit -m "chore: adiciona segredo de teste"
git rm --cached segredo.env
Add-Content -Path .gitignore -Value '*.env'
git add .gitignore
git commit -m "chore: para de rastrear arquivos .env"
git log --oneline -- segredo.env
```

`git rm --cached` responde `rm 'segredo.env'` e mantém o arquivo na pasta (confira com `Test-Path segredo.env`, que dá `True`). O último comando mostra os dois commits que mexeram no arquivo:

```text
5b1d9a2 chore: para de rastrear arquivos .env
c3e8f41 chore: adiciona segredo de teste
```

O que isso significa: o conteúdo continua acessível no commit antigo, por exemplo com `git show c3e8f41:segredo.env`. Se fosse uma chave verdadeira e o repositório estivesse no GitHub, ela estaria vazada: o certo é revogá-la no painel do provedor e gerar outra.

### Desafio: README do "Monitor da Selic"

Modelo (preencha as decisões com dados do site do Banco Central, na página do Copom):

````text
# Monitor da Selic

Acompanha as decisões do Copom e a taxa Selic meta.

## Últimas decisões

| Reunião | Selic meta (% a.a.) |
| --- | --- |
| <data> | <taxa> |
| <data> | <taxa> |
| <data> | <taxa> |

## Como rodar

1. Clone o repositório.
2. Entre na pasta.
3. Gere o relatório.

```powershell
git clone https://github.com/<usuario>/monitor-selic.git
Set-Location monitor-selic
```

Fonte: [Banco Central do Brasil](https://www.bcb.gov.br/), página do Copom.
````

Confira na pré-visualização (Ctrl+Shift+V): a tabela precisa de linha em branco antes e da linha `| --- | --- |`.

---

## 2.5 Repositório remoto

### Básico: ler `git remote -v` e `git status`

```text
origin	https://github.com/seu-usuario/curso-ia.git (fetch)
origin	https://github.com/seu-usuario/curso-ia.git (push)
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

- `origin ... (fetch)`: endereço de onde o Git busca novidades.
- `origin ... (push)`: endereço para onde o Git envia. Costumam ser iguais.
- `On branch main`: a branch atual.
- `up to date with 'origin/main'`: nenhum commit só seu e nenhum só do GitHub, pelo que o Git sabia na última conversa (rode `git fetch` antes para ter certeza).
- `working tree clean`: nada modificado na pasta.

### Intermediário: `git log main..origin/main`

```powershell
git fetch
git log --oneline main..origin/main
git pull
```

`main..origin/main` lista os commits que estão em `origin/main` e não estão na sua `main`, ou seja, o que o `pull` vai trazer. Saída esperada, uma linha:

```text
c81f2aa Update m02.md
```

(`Update m02.md` é a mensagem padrão que o site sugere; se você escreveu outra, aparece a sua.)

### Desafio: divergência

Depois do commit local e do commit no site:

```powershell
git fetch
git status
```

```text
Your branch and 'origin/main' have diverged,
and have 1 and 1 different commits each, respectively.
```

Ahead 1 e behind 1. Como as mudanças estão em linhas distantes (começo e fim do arquivo), o `git pull` junta sem conflito e cria um commit de merge:

```powershell
git pull
git log --oneline --graph -5
git push
```

```text
*   9d2e7c1 Merge branch 'main' of https://github.com/seu-usuario/curso-ia
|\
| * c81f2aa Update m02.md
* | 4a5b6c7 docs(notas): acrescenta linha no fim
|/
* b72d0e4 Create m02.md
```

Commits novos na `main` depois do pull: 2 (o do site e o de merge), além do seu.

---

## 2.6 Branches e merge

### Básico: `inclui-junho`

```powershell
git switch -c inclui-junho
Add-Content -Path dados-ipca.csv -Value '2024-06,0.21'
git commit -am "feat(dados): inclui IPCA de junho"
git switch main
git merge inclui-junho
git branch -d inclui-junho
```

O merge mostra `Fast-forward`, porque a `main` não andou desde que a branch nasceu.

### Intermediário: duas branches

```powershell
git switch -c secao-alimentos
Set-Content -Path alimentos.md -Value '# Alimentos'
git add alimentos.md
git commit -m "docs: cria seção de alimentos"
git switch main
git switch -c secao-servicos
Set-Content -Path servicos.md -Value '# Servicos'
git add servicos.md
git commit -m "docs: cria seção de serviços"
git switch main
git merge secao-alimentos
git merge --no-edit secao-servicos
git log --oneline --graph -5
```

O primeiro merge é fast-forward (a `main` não tinha andado). O segundo gera merge commit, porque a `main` já tinha recebido o commit de alimentos depois que `secao-servicos` nasceu:

```text
*   e1f2a3b Merge branch 'secao-servicos'
|\
| * c4d5e6f docs: cria seção de serviços
* | 7a8b9c0 docs: cria seção de alimentos
|/
* 94b1f35 docs: adiciona acumulado do trimestre
```

### Desafio: branch apagada e recriada

```powershell
git switch -c experimento
Add-Content -Path notas-grafico.md -Value 'teste 1'
git commit -am "docs: teste 1"
Add-Content -Path notas-grafico.md -Value 'teste 2'
git commit -am "docs: teste 2"
git switch main
git branch -d experimento
```

```text
error: the branch 'experimento' is not fully merged.
```

```powershell
git branch -D experimento
git reflog -5
```

```text
94b1f35 HEAD@{0}: checkout: moving from experimento to main
d1e2f3a HEAD@{1}: commit: docs: teste 2
b4c5d6e HEAD@{2}: commit: docs: teste 1
```

```powershell
git branch experimento d1e2f3a
git log --oneline -2 experimento
```

A lição: apagar uma branch apaga só a etiqueta. Os commits continuam no banco de dados do Git e são achados pelo reflog por um bom tempo (30 dias, no padrão, para commits fora de qualquer branch).

---

## 2.7 Conflitos de merge

### Básico: Accept Incoming

```powershell
Set-Location $HOME\cursos\curso-ia
powershell -ExecutionPolicy Bypass -File .\exercicios\m02\criar-conflito.ps1
Set-Location $HOME\treino-git\conflito
git merge revisao-orientador
code .
```

No VS Code, clique em **Accept Incoming Change** e salve. Depois:

```powershell
git add relatorio-inflacao.md
git commit --no-edit
Get-Content relatorio-inflacao.md
git log --oneline --graph
```

```text
# Relatorio de inflacao 2024

O IPCA de 2024 foi de 4,83%, segundo o IBGE.
Conclusao: o IPCA estourou o teto da meta, que era de 4,5%.

Autor: equipe de conjuntura
```

O gráfico mostra o losango do merge, como no passo 9 do capítulo.

### Intermediário: conflito no título com o merge editor

```powershell
Set-Location $HOME\treino-git\relatorio-ipca
git switch -c titulo-a
# no VS Code, troque o título para "# Relatório de inflação: 2024"
git commit -am "docs: muda título para incluir o ano"
git switch main
git switch -c titulo-b
# troque o título para "# Inflação ao consumidor (IPCA)"
git commit -am "docs: muda título para citar o índice"
git switch main
git merge titulo-a
git merge titulo-b
```

O segundo merge dá conflito. No VS Code, clique em **Resolve in Merge Editor**. Descrição esperada: o painel **Incoming** (esquerda) mostrava o título da `titulo-b`; o **Current** (direita) mostrava o título que já estava na `main`, vindo da `titulo-a`; o **Result** (embaixo) era o arquivo final, onde escrevi o título combinado antes de clicar em **Complete Merge**. Finalize com `git commit --no-edit`.

### Desafio: modify/delete

```powershell
git switch -c apaga-notas
git rm notas-grafico.md
git commit -m "docs: apaga notas do gráfico"
git switch main
git switch -c edita-notas
Add-Content -Path notas-grafico.md -Value 'Cor: azul.'
git commit -am "docs: define cor do gráfico"
git switch main
git merge apaga-notas
git merge edita-notas
```

O primeiro merge é fast-forward e apaga o arquivo na `main`. O segundo dá:

```text
CONFLICT (modify/delete): notas-grafico.md deleted in HEAD and modified in edita-notas.  Version edita-notas of notas-grafico.md left in tree.
Automatic merge failed; fix conflicts and then commit the result.
```

E o `git status` mostra `deleted by us: notas-grafico.md`. Para **manter** o arquivo (versão editada): `git add notas-grafico.md` e `git commit --no-edit`. Para **apagar**: `git rm notas-grafico.md` e `git commit --no-edit`.

---

## 2.8 Boas mensagens de commit

### Básico: reescrever 4 mensagens

| Original | Reescrita |
| --- | --- |
| `arrumei o readme` | `docs(readme): corrige links da seção de dados` |
| `novo gráfico` | `feat(grafico): adiciona gráfico do IPCA mensal` |
| `tirei arquivos inúteis` | `chore: remove arquivos temporários` |
| `bug no cálculo do acumulado` | `fix(calculo): usa produto dos fatores no acumulado` |

Outras descrições servem, desde que tenham tipo, ação no presente e o que mudou.

### Intermediário: dois commits, um com corpo

```powershell
Add-Content -Path dados-ipca.csv -Value '2024-09,0.44'
git add dados-ipca.csv
git commit -m "feat(dados): inclui IPCA de setembro de 2024"
# no VS Code, acrescente uma frase ao relatorio-inflacao.md e salve
git add relatorio-inflacao.md
git commit -m "docs(relatorio): comenta a deflação de agosto" -m "A queda de agosto foi pontual; setembro voltou a subir. Registrado para não parecer erro nos dados."
git log -2
```

O `git log -2` mostra os dois commits; o segundo com o corpo separado por uma linha em branco.

### Desafio: investigar o histórico do curso

Capítulo com mais commits no módulo 1:

```powershell
Set-Location $HOME\cursos\curso-ia
git log --format=%s --grep "(m01)" | ForEach-Object { if ($_ -match '1\.\d+') { $Matches[0] } } | Group-Object | Sort-Object Count -Descending | Select-Object -First 3 Count, Name
```

- `--format=%s --grep "(m01)"`: só os assuntos dos commits do módulo 1.
- `-match '1\.\d+'`: captura o número do capítulo (como `1.2`) em `$Matches[0]`.
- `Group-Object` e `Sort-Object`: contam e ordenam.

Primeiro commit do módulo 1:

```powershell
git log --reverse --oneline --grep "(m01)" | Select-Object -First 1
```

`--reverse` inverte a ordem (do mais antigo ao mais novo), e `Select-Object -First 1` pega o primeiro. Como o curso segue "um commit por capítulo", é comum todos os capítulos terem 1 commit; nesse caso, diga isso na resposta.

---

## 2.9 Pull requests e issues

### Básico: issue com lista e código

Exemplo de descrição:

````text
No capítulo 2.6, depois do merge, rodei:

```powershell
git branch -d analise-trimestral
```

- Os commits da branch somem?
- Dá para recuperar a branch depois?
````

Resposta no comentário de fechamento: os commits continuam na `main`; a branch é só uma etiqueta e pode ser recriada com `git branch <nome> <hash>`.

### Intermediário: Squash and merge

```powershell
git switch main
git pull
git switch -c resumo-2-9
# edite notas\m02.md e salve
git commit -am "docs(notas): começa resumo do capítulo 2.9"
# edite de novo e salve
git commit -am "docs(notas): completa resumo do capítulo 2.9"
git push -u origin resumo-2-9
```

Abra o PR, escolha **Squash and merge** no menu do botão e confirme. A `main` ganha **1** commit (os 2 viram 1). Depois:

```powershell
git switch main
git pull
git branch -d resumo-2-9
```

```text
error: the branch 'resumo-2-9' is not fully merged.
```

Por quê: o squash criou um commit **novo**, com outro hash, que não contém os 2 commits originais da branch. Para o Git, eles não foram incorporados. Como o PR está Merged no site, é seguro usar `git branch -D resumo-2-9`.

### Desafio: revisão com pedido de mudança

1. Crie a branch, faça um commit, `git push -u origin <branch>`, abra o PR.
2. Em **Files changed**, comente uma linha ("falta a fonte") e envie a revisão como **Comment**.
3. Corrija localmente, `git commit -am "docs: inclui a fonte"` e `git push`. O PR mostra o commit novo na hora.
4. **Merge pull request** (merge commit) → **Confirm merge** → **Delete branch**.
5. `git switch main`, `git pull`, `git log --oneline --graph -6`:

```text
*   f0e1d2c Merge pull request #5 from seu-usuario/<branch>
|\
| * a9b8c7d docs: inclui a fonte
| * 6f5e4d3 docs: primeira versão
|/
* 1a2b3c4 ...
```

---

## 2.10 Desfazer coisas

### Básico: comando seguro

| Situação | Comando |
| --- | --- |
| (a) Apaguei um parágrafo, sem `add` | `git restore relatorio-inflacao.md` (atenção: descarta todas as mudanças não adicionadas desse arquivo) |
| (b) `git add .` pegou o `rascunho.tmp` | `git restore --staged rascunho.tmp` (e depois coloque `*.tmp` no `.gitignore`) |
| (c) Mensagem com `fevereito`, sem push | `git commit --amend -m "docs: adiciona IPCA de fevereiro"` |
| (d) Número errado num commit enviado ontem | `git revert <hash>` e `git push` (ou um commit novo `fix:` com o número certo) |

### Intermediário: juntar 3 commits

```powershell
Add-Content -Path dados-ipca.csv -Value '2024-11,0.39'
git commit -am "feat(dados): inclui novembro"
Add-Content -Path dados-ipca.csv -Value '2024-12,0.52'
git commit -am "feat(dados): inclui dezembro"
# no VS Code, acrescente "O IPCA de 2024 fechou em 4,83%." ao relatório e salve
git commit -am "docs: registra o IPCA do ano"
git log --oneline -3
git reset --soft HEAD~3
git commit -m "feat(dados): fecha a série de 2024"
git log --oneline -3
```

Antes: os 3 commits no topo. Depois: 1 commit `feat(dados): fecha a série de 2024` no topo, com as três mudanças. (Se você já tinha novembro do capítulo 2.11, o CSV fica com a linha repetida; apague uma.)

### Desafio: recuperar tudo pelo reflog

```powershell
git switch -c perigo
Add-Content -Path notas-grafico.md -Value 'p1'
git commit -am "docs: p1"
Add-Content -Path notas-grafico.md -Value 'p2'
git commit -am "docs: p2"
git switch main
git branch -D perigo
git reset --hard HEAD~2
git reflog -6
```

Saída esperada (hashes diferentes):

```text
68112ba HEAD@{0}: reset: moving to HEAD~2
4cf8b6c HEAD@{1}: checkout: moving from perigo to main
eedc1c5 HEAD@{2}: commit: docs: p2
abe2fc9 HEAD@{3}: commit: docs: p1
4cf8b6c HEAD@{4}: checkout: moving from main to perigo
```

- `HEAD@{1}` (`4cf8b6c`): onde a `main` estava antes do reset.
- `HEAD@{2}` (`eedc1c5`): a ponta da branch `perigo`.

```powershell
git branch perigo "HEAD@{2}"
git reset --hard "HEAD@{1}"
git log --oneline -1
git log --oneline -1 perigo
```

A `main` volta a `4cf8b6c` e a `perigo` volta a `eedc1c5`. Cuidado: depois do primeiro comando os números `HEAD@{n}` não mudam (criar branch não move o `HEAD`), mas depois do `reset` mudam; por isso a ordem acima.

---

## 2.11 Rebase, tags e releases

### Básico: SemVer a partir de `v0.3.1`

| Caso | Versão |
| --- | --- |
| (a) Uma correção | `v0.3.2` |
| (b) Uma funcionalidade nova | `v0.4.0` |
| (c) Mudança que quebra o formato | `v1.0.0` pela regra do capítulo. Observação: na fase `0.x`, a especificação SemVer permite mudanças a qualquer momento, e muitos projetos sobem só a MENOR (`v0.4.0`) |
| (d) Duas correções e uma funcionalidade | `v0.4.0` (a funcionalidade manda; a CORREÇÃO volta a zero) |

### Intermediário: rebase × merge

Seja $`N`$ o número de commits da `main` antes de começar. A branch tem 2 commits; a `main` ganha 1.

- Com rebase e depois merge (fast-forward): $`N + 1 + 2 = N + 3`$.
- Com merge direto: $`N + 1 + 2 + 1 = N + 4`$ (o último é o commit de merge).

```powershell
(git log --oneline).Count
```

A diferença entre os dois cenários é exatamente 1: o commit de merge.

### Desafio: conflito no rebase e tag `v0.2`

```powershell
git switch -c ajuste-titulo
# no VS Code, mude a primeira linha do relatório e salve
git commit -am "docs: ajusta título"
git switch main
# mude a mesma linha de outro jeito e salve
git commit -am "docs: muda título na main"
git switch ajuste-titulo
git rebase main
```

```text
CONFLICT (content): Merge conflict in relatorio-inflacao.md
error: could not apply 3e4f5a6... docs: ajusta título
```

Resolva no VS Code, depois:

```powershell
git add relatorio-inflacao.md
git rebase --continue
git switch main
git merge ajuste-titulo
git log --oneline v0.1..HEAD
git tag -a v0.2 -m "v0.2: novembro e dezembro, metodologia e título revisado"
```

O `git rebase --continue` pode abrir o VS Code com a mensagem do commit; feche a aba para aceitar. `v0.1..HEAD` lista os commits desde a `v0.1`, que servem de base para a mensagem da tag.

---

## 2.12 GitHub Actions

### Básico: ler o `pages.yml`

Com o arquivo do curso (confira no seu):

1. Eventos: `push` na branch `main` e `workflow_dispatch` (botão Run workflow).
2. Dois jobs: `build` e `deploy`; o `deploy` depende do `build` (`needs: build`).
3. `actions/deploy-pages@v5` (ou a versão que estiver no seu arquivo).

### Intermediário: fazer a verificação falhar

```powershell
git switch main
git pull
git switch -c testa-falha
# no VS Code, em .github\workflows\verificar-site.yml, troque site/index.html por site/indice.html no passo de conferência
git commit -am "ci: testa falha da verificação"
git push -u origin testa-falha
```

Abra o PR. A verificação fica com X vermelho. No log do passo `Conferir se o site foi gerado`, a última linha é:

```text
Error: Process completed with exit code 1.
```

O `test -s site/indice.html` retornou erro porque o arquivo não existe. Desfaça a troca, `git commit -am "ci: corrige o nome do arquivo conferido"` e `git push`: o PR fica verde. Feche o PR sem merge (o arquivo da `main` já está certo) e apague a branch.

### Desafio: minutos e versão do Python

Plano Pro, cota de US$ 18 por mês:

- Windows (US$ 0,010/min): $`18 / 0{,}010 = 1.800`$ minutos; com 3 minutos por execução, $`1.800 / 3 = 600`$ execuções.
- Linux (US$ 0,006/min): $`18 / 0{,}006 = 3.000`$ minutos; $`3.000 / 3 = 1.000`$ execuções.

Passo a acrescentar no `verificar-site.yml`, depois do setup-python:

```text
      - name: Mostrar a versão do Python
        run: python --version
```

No log aparece `Python 3.14.x` (o último número depende da versão instalada no runner).

---

## 2.13 GitHub Pages

### Básico: os três endereços

| O quê | Endereço |
| --- | --- |
| Site do curso | `https://seu-usuario.github.io/curso-ia/` |
| Site de usuário | `https://seu-usuario.github.io` |
| Perfil | `https://github.com/seu-usuario` |

### Intermediário: mudança via PR e cronômetro

```powershell
git switch main
git pull
git switch -c readme-versao-online
# no VS Code, acrescente ao README: "Versão online: https://seu-usuario.github.io/curso-ia/"
git commit -am "docs(readme): adiciona link da versão online"
git push -u origin readme-versao-online
```

Abra o PR, faça o merge e anote a hora. Na aba Actions, a execução do workflow de publicação começa sozinha (evento `push` na `main`). O tempo típico do merge ao site atualizado fica entre 1 e 3 minutos; o teto documentado é de 10 minutos. Depois: `git switch main`, `git pull`, `git branch -d readme-versao-online`.

### Desafio: README de perfil completo

````text
# Olá, eu sou o Gustavo

Estudante de Economia no Insper. Aprendendo IA aplicada a economia e finanças.

## Projetos

| Projeto | O que faz | Link |
| --- | --- | --- |
| Curso de IA | Apostila e site publicados com GitHub Actions | [site](https://seu-usuario.github.io/curso-ia/) |
| Relatório de inflação | Série do IPCA de 2024 com Git | (em breve) |
| Portfólio | Página pessoal | [site](https://seu-usuario.github.io) |

## O que estou estudando

- Git e GitHub
- Python para dados (próximo módulo)

## Contato

- LinkedIn: https://www.linkedin.com/in/<seu-perfil>
````

A lista do que falta sai do guia em `portfolio/`; itens típicos: foto ou avatar profissional, uma frase de objetivo, projetos com descrição de resultado e o link do currículo.
