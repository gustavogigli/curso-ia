# Soluções do Módulo 0. Preparando o computador

Os exemplos usam `gustavo` como nome da pasta de usuário. Troque pelo seu. Números de versão variam: o que importa é o formato.

## 0.1 Arquivos, pastas e caminhos

### Básico: grade em pastas e "Copiar como caminho"

1. Explorador > **Documentos** > entre em `insper\2026-2`.
2. Botão direito > **Novo** > **Pasta**, uma por disciplina: por exemplo `econometria`, `macro-ii`, `micro-ii`, `financas`, `estatistica-ii`.
3. Botão direito em `econometria` > **Copiar como caminho** (ou `Ctrl` + `Shift` + `C`).
4. Em `insper`, botão direito > **Novo** > **Documento de Texto**, nomeie `caminhos.txt`, abra e cole.

Conteúdo esperado de `caminhos.txt`:

```text
"C:\Users\gusta\Documents\insper\2026-2\econometria"
```

Comentário: as aspas vêm junto e são úteis no terminal se houver espaço no caminho. Se seus Documentos estão no OneDrive, o caminho começa com `C:\Users\gusta\OneDrive\Documentos` (ou `OneDrive\Documents`), e tudo bem para arquivos de disciplina.

### Intermediário: de `.txt` para `.csv`

1. Em `dados\bcb\selic`, botão direito > **Novo** > **Documento de Texto** > nome `selic.txt`. Abra, escreva `data;meta_selic`, salve.
2. Com **Exibir > Mostrar > Extensões de nomes de arquivos** ligado, renomeie para `selic.csv`. Aparece o aviso "Se você alterar a extensão de nome de arquivo, o arquivo poderá ficar inutilizável". Clique **Sim**.
3. Duplo clique.

Resposta esperada: abre no **Excel** (se o Office estiver instalado) ou no programa associado a `.csv`. Mudou porque o Windows escolhe o programa pela extensão, não pelo conteúdo. O conteúdo continua sendo o mesmo texto; só a extensão mudou. Se as extensões estivessem ocultas, você teria renomeado para `selic.csv.txt` sem perceber, e ele continuaria abrindo no Bloco de Notas.

### Desafio: comprimento, profundidade, folga e caminho relativo

Caminho absoluto (Documentos fora do OneDrive não importa aqui, porque `dados` está direto na pasta do usuário):

```text
C:\Users\gusta\dados\bcb\selic\selic.csv
```

- Comprimento: $`L = 42`$ caracteres (conte letra por letra, incluindo `C:` e todas as `\`).
- Profundidade: 5 pastas (`Users`, `gustavo`, `dados`, `bcb`, `selic`).
- Folga: $`259 - 42 = 217`$.
- Caminho relativo a partir de `C:\Users\gusta\Documents\insper\2026-2\econometria`: suba até `gustavo` (4 níveis: `2026-2`, `insper`, `Documents`, `gustavo`) e desça:

```text
..\..\..\..\dados\bcb\selic\selic.csv
```

Se Documentos estiver no OneDrive (`C:\Users\gusta\OneDrive\Documentos\insper\2026-2\econometria`), é preciso um nível a mais: `..\..\..\..\..\dados\bcb\selic\selic.csv`. Se o seu nome de usuário tiver outro tamanho, $`L`$ muda: `gusta` no lugar de `gustavo` dá 40.

Para conferir o comprimento no PowerShell (opcional, depois do 0.2):

```powershell
'C:\Users\gusta\dados\bcb\selic\selic.csv'.Length
```

Saída esperada:

```text
42
```

## 0.2 Abrindo o PowerShell e o Windows Terminal

### Básico

```powershell
$PSVersionTable.PSVersion
Get-Location
```

Saída esperada (os dois últimos números da versão variam):

```text
Major  Minor  Build  Revision
-----  -----  -----  --------
5      1      26100  7019

Path
----
C:\Users\gusta
```

Resposta: versão 5.1 (Windows PowerShell), pasta atual `C:\Users\gusta`, porque o Terminal aberto pelo menu Iniciar começa na pasta do usuário.

### Intermediário

- Por **Abrir no Terminal**: prompt `PS C:\Users\gusta\Documents\insper\2026-2\econometria>`, aba com título **Windows PowerShell** (ou o nome do perfil padrão do Terminal).
- Pela barra de endereço (`powershell` + `Enter`): o mesmo prompt, numa janela de PowerShell; o título mostra o caminho do programa, algo como `C:\WINDOWS\System32\WindowsPowerShell\v1.0\powershell.exe`, ou abre como aba do Windows Terminal se ele for o terminal padrão.

O que importa: nos dois casos a pasta atual é `econometria`, sem precisar navegar.

### Desafio

| Comando | No CMD | No PowerShell |
| --- | --- | --- |
| `dir` | Lista os arquivos da pasta, com data, hora e tamanho | Lista os arquivos, com colunas `Mode`, `LastWriteTime`, `Length`, `Name` |
| `irm` | `'irm' não é reconhecido como um comando interno ou externo...` | Pergunta o parâmetro que falta: `cmdlet Invoke-RestMethod na posição 1 do pipeline de comando. Forneça valores para os seguintes parâmetros: Uri:` (aperte `Ctrl` + `C` para sair) |

Explicação: `dir` é um comando nativo do CMD e, no PowerShell, existe um apelido `dir` para `Get-ChildItem`, criado justamente para quem vinha do CMD. `irm` é apelido de `Invoke-RestMethod`, que só existe no PowerShell.

## 0.3 Instalando Git, VS Code, Node.js e Python com o winget

### Básico

```powershell
winget install --id Microsoft.VisualStudioCode -e --source winget --accept-package-agreements --accept-source-agreements
winget install --id Git.Git -e --source winget --accept-package-agreements --accept-source-agreements
winget install --id OpenJS.NodeJS.LTS -e --source winget --accept-package-agreements --accept-source-agreements
winget install --id Python.Python.3.14 -e --source winget --accept-package-agreements --accept-source-agreements
```

Última linha esperada de cada um:

```text
Instalado com êxito
```

Se o programa já estava instalado, o winget responde algo como `Encontrado um pacote existente já instalado. Tentando atualizar o pacote instalado...` ou `Nenhuma atualização disponível encontrada`. Também conta como sucesso.

Depois, **feche a janela inteira** do Terminal, abra outra e rode:

```powershell
git --version
```

```text
git version 2.56.1.windows.2
```

### Intermediário

```powershell
Get-Command python -All
where.exe python
py --list
```

Saída típica:

```text
CommandType     Name           Version      Source
-----------     ----           -------      ------
Application     python.exe     3.14.11...   C:\Users\gusta\AppData\Local\Programs\Python\Python314\python.exe
Application     python.exe     0.0.0.0      C:\Users\gusta\AppData\Local\Microsoft\WindowsApps\python.exe

C:\Users\gusta\AppData\Local\Programs\Python\Python314\python.exe
C:\Users\gusta\AppData\Local\Microsoft\WindowsApps\python.exe

 -V:3.14 *        Python 3.14 (64-bit)
 -V:ContinuumAnalytics/Anaconda313-64 Anaconda py3.13 (64-bit)
```

Resposta: roda o `Python314\python.exe`, que está em 1º lugar entre os `python` encontrados. O Anaconda não aparece em `Get-Command` nem em `where.exe` (não está no PATH), mas pode aparecer em `py --list`, porque o lançador procura as instalações registradas no Windows, não só o PATH. Se em vez disso o primeiro for `anaconda3\python.exe`, o Anaconda foi posto no PATH; no curso, use `py`.

### Desafio

```powershell
winget list --id Git.Git
winget upgrade
($env:Path -split ';').Count
$env:Path -split ';'
```

Saída típica:

```text
Nome Id      Versão     Origem
--------------------------------
Git  Git.Git 2.56.1.2   winget

(lista de programas com atualização disponível, ou "Nenhum pacote instalado encontrado..." / "Nenhuma atualização disponível")

12

C:\WINDOWS\system32
C:\WINDOWS
...
C:\Users\gusta\AppData\Local\Programs\Python\Python314\
C:\Users\gusta\AppData\Local\Microsoft\WindowsApps
...
```

Resposta modelo: "Meu PATH tem 12 pastas (o seu pode ter outro número; às vezes há uma linha vazia no fim, por causa de um `;` sobrando). A pasta `Python314` está na posição 8 e a `WindowsApps` na 9. Se trocassem de lugar, `python` rodaria o atalho da Microsoft Store, porque o shell para no primeiro `python.exe` que encontra."

Leitura dos comandos:
- `$env:Path`: a variável de ambiente PATH no PowerShell.
- `-split ';'`: corta o texto em pedaços a cada `;`, gerando uma lista.
- `( ... ).Count`: quantos itens a lista tem.

## 0.4 Configurando o VS Code

### Básico

No Windows Terminal, aberto em `econometria` (por **Abrir no Terminal**):

```powershell
code .
```

No VS Code, confie na pasta, aperte `Ctrl` + `J`. Prompt esperado no terminal integrado:

```text
PS C:\Users\gusta\Documents\insper\2026-2\econometria>
```

### Intermediário

```powershell
code --install-extension ms-python.python
code --install-extension ms-toolsai.jupyter
code --install-extension anthropic.claude-code
code --install-extension MS-CEINTL.vscode-language-pack-pt-BR
code --list-extensions
```

Saída esperada do último comando (pode haver outros itens):

```text
anthropic.claude-code
ms-ceintl.vscode-language-pack-pt-br
ms-python.debugpy
ms-python.python
ms-python.vscode-pylance
ms-toolsai.jupyter
ms-toolsai.jupyter-keymap
ms-toolsai.jupyter-renderers
ms-toolsai.vscode-jupyter-cell-tags
ms-toolsai.vscode-jupyter-slideshow
```

Companheiras (não instaladas diretamente): `ms-python.debugpy` (depurador do Python, instalado junto com a extensão Python), `ms-python.vscode-pylance` (análise de código Python) e as extensões `ms-toolsai.*` extras que o Jupyter traz. A lista exata depende das versões; o importante é entender que uma extensão pode instalar outras.

### Desafio

Com `"editor.renderWhitespace": "all"`, crie `teste-espacos.txt` com:

| Linha digitada | O que aparece | Caracteres |
| --- | --- | --- |
| `selic` | `selic` | 5 |
| `selic` + um espaço | `selic·` | 6 |
| tabulação + `ipca` | `→   ipca` (seta seguida do recuo) | 5 |

A linha 2 parece igual à 1 sem a opção ligada, mas tem um caractere a mais. A linha 3 ocupa visualmente o espaço de vários caracteres, mas a tabulação é **um** caractere só. Para conferir as contagens, a barra de status do VS Code mostra `Col` (coluna) quando o cursor está no fim da linha: coluna 6, 7 e 6, respectivamente (a coluna é o número de caracteres + 1; com tabulação, o VS Code pode mostrar a coluna visual, conforme o tamanho da tabulação).

## 0.5 Claude Code no Windows

### Básico

```powershell
claude --version
claude doctor
```

Saída esperada:

```text
2.1.352 (Claude Code)
```

e um relatório do `doctor` sem erros. Avisos comuns e o que significam: atualização automática com falha recente (rode `claude update`), ou configuração com erro de sintaxe (o próprio aviso diz o arquivo).

### Intermediário

Na pasta `curso-ia` (botão direito > **Abrir no Terminal**):

```powershell
claude
```

Com `Shift` + `Tab` até `⏸ manual mode on`, envie:

```text
O que é o arquivo CLAUDE.md desta pasta e quais regras dele mudam as respostas que eu recebo? Não altere nada.
```

Resposta esperada (em essência): o `CLAUDE.md` é lido automaticamente no início de cada sessão; regras que afetam as respostas incluem, por exemplo, "analogia simples primeiro, teoria depois", "exemplo numérico concreto em todo conceito", "português do Brasil com o termo em inglês traduzido na primeira vez", "exemplos de economia e finanças", "pesquisar na web o que muda com o tempo" e "teto de custo de US$ 20 por mês em API". Saída com `/exit` (ou `Ctrl` + `C` duas vezes).

### Desafio

Em `curso-ia\exercicios\m00`:

```powershell
powershell -ExecutionPolicy Bypass -File .\criar-pasta-bagunca.ps1
```

```text
Pasta criada: C:\Users\gusta\treino-m00\bagunca
14 arquivos vazios criados.
```

Depois, no Explorador, abra `%USERPROFILE%\treino-m00\bagunca` > botão direito no espaço vazio > **Abrir no Terminal** (ou abra o terminal em `treino-m00` e clique com o botão direito na pasta `bagunca`). Rode `claude`, confie na pasta, mude para modo manual e peça:

```text
Organize os arquivos desta pasta em subpastas: econometria, macro, micro, dados-bcb e outros. Não apague nada. Antes de mover, me mostre o plano. No fim, aponte arquivos com nome suspeito ou duplicado.
```

Árvore final esperada (pequenas variações são aceitáveis):

```text
bagunca\
├── dados-bcb\
│   ├── cambio_ptax_dolar.csv
│   ├── focus_expectativas.xlsx
│   ├── ipca_mensal_2026.csv
│   └── selic_meta_copom.csv
├── econometria\
│   ├── Lista1_Econometria.pdf
│   ├── lista2 econometria FINAL (1).pdf
│   ├── lista2 econometria FINAL.pdf
│   └── notas_monitoria_econometria.md
├── macro\
│   ├── foto_quadro_aula_macro.jpg
│   ├── Macro_P1_resumo.docx
│   └── macro - slides aula 3.pptx
├── micro\
│   └── Micro_II_exercicios.xlsx
└── outros\
    ├── anotacoes.txt
    └── relatorio.pdf.txt
```

- Pedidos de permissão: depende de como ele agrupa as ações. Em geral, um para criar as pastas e um ou alguns para mover os arquivos (cada comando de terminal pede licença no modo manual). Entre 2 e 15 é normal.
- Arquivos suspeitos: `relatorio.pdf.txt` (dupla extensão: parece PDF, mas é texto) e o par `lista2 econometria FINAL.pdf` / `lista2 econometria FINAL (1).pdf` (provável duplicata de download).
- Se ele quiser apagar algo, recuse com `Esc`: o pedido dizia para não apagar.

## 0.6 Checklist final

### Básico

| Ferramenta | Comando | Versão (exemplo) |
| --- | --- | --- |
| Git | `git --version` | `git version 2.56.1.windows.2` |
| Node.js | `node -v` | `v26.15.1` |
| npm | `npm -v` (ou `npm.cmd -v`) | `11.6.2` |
| Python | `python --version` | `Python 3.14.11` |
| Lançador py | `py --version` | `Python 3.14.11` |
| VS Code | `code --version` | `1.107.0` (primeira linha) |
| Claude Code | `claude --version` | `2.1.352 (Claude Code)` |

Se `npm -v` deu erro de `npm.ps1`, registre a versão obtida com `npm.cmd -v` e anote que o bloqueio é da política de execução (resolvido no 1.6).

### Intermediário

Em `exercicios\m00`:

```powershell
powershell -ExecutionPolicy Bypass -File .\verificar-ambiente.ps1
$LASTEXITCODE
```

Saída esperada (final):

```text
Resumo: 7 de 7 ferramentas OK.
Tudo pronto para o modulo 1.
0
```

Explicação: `$LASTEXITCODE` guarda o código de saída do último programa externo, aqui o `powershell` que rodou o script. `0` significa que todas as ferramentas passaram (o script terminou com `exit 0`). Se faltasse qualquer uma, seria `1`.

### Desafio

Num terminal **novo** em `exercicios\m00`:

```powershell
$env:Path = 'C:\Windows\System32;C:\Windows\System32\WindowsPowerShell\v1.0'
powershell -ExecutionPolicy Bypass -File .\verificar-ambiente.ps1
```

Saída esperada:

```text
Verificacao do ambiente do curso-ia
PowerShell 5.1.26100.7019

[FALTANDO] Git          comando 'git' nao encontrado no PATH
[FALTANDO] Node.js      comando 'node' nao encontrado no PATH
[FALTANDO] npm          comando 'npm' nao encontrado no PATH
[FALTANDO] Python       comando 'python' nao encontrado no PATH
[FALTANDO] Lancador py  comando 'py' nao encontrado no PATH
[FALTANDO] VS Code      comando 'code' nao encontrado no PATH
[FALTANDO] Claude Code  comando 'claude' nao encontrado no PATH

Resumo: 0 de 7 ferramentas OK.
Faltando: Git, Node.js, npm, Python, Lancador py, VS Code, Claude Code
Veja a tabela "Se falhar, faca isso" no capitulo 0.6.
```

Respostas:
- 7 FALTANDO (pode ser 6 se o seu `py.exe` estiver em `C:\Windows\System32`, que ficou no PATH).
- Sim, o script chegou ao resumo: nenhuma falta interrompeu a verificação, graças a `-ErrorAction SilentlyContinue` e ao `try`/`catch`.
- Fechar a janela desfaz a simulação porque `$env:Path = ...` muda só a cópia do PATH **daquele processo** (a janela e os programas abertos a partir dela). O PATH gravado no Windows não foi tocado; a próxima janela lê o PATH original de novo.
