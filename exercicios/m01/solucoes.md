# Soluções do Módulo 1. Terminal

Tente cada exercício antes de ler a solução. As saídas mostradas são as do Windows PowerShell 5.1 em português. No PowerShell 7, tabelas e erros podem vir em formato mais curto e em inglês. Onde aparece `gustavo`, você verá o seu nome de usuário.

Os exercícios de 1.3 em diante partem da pasta de treino organizada na Mão na massa do capítulo 1.3. Se ela estiver diferente, recrie com `.\exercicios\m01\criar-bagunca.ps1 -Recriar` e refaça os passos 8 a 12 do 1.3.

---

## 1.1 Anatomia de um comando

### Básico

| Comando | Comando (verbo) | Parâmetros com valor | Switches | Argumentos posicionais |
| --- | --- | --- | --- | --- |
| (a) `Get-ChildItem ~\Downloads -Filter *.xlsx -Recurse` | `Get-ChildItem` | `-Filter *.xlsx` | `-Recurse` | `~\Downloads` (vai para `-Path`) |
| (b) `Copy-Item selic.csv -Destination dados\ -Force` | `Copy-Item` | `-Destination dados\` | `-Force` | `selic.csv` (vai para `-Path`) |
| (c) `Get-Content ata.txt -Tail 5` | `Get-Content` | `-Tail 5` | nenhum | `ata.txt` (vai para `-Path`) |

Comentário: o jeito de reconhecer um switch é que o próximo item depois dele não é um valor dele. Em (b), `-Force` está no fim e não leva nada.

### Intermediário

```powershell
Get-Command -Noun Location
Get-Alias pwd
Get-Alias cat
```

Saída esperada:

```text
CommandType     Name                Version    Source
-----------     ----                -------    ------
Cmdlet          Get-Location        3.1.0.0    Microsoft.PowerShell.Management
Cmdlet          Pop-Location        3.1.0.0    Microsoft.PowerShell.Management
Cmdlet          Push-Location       3.1.0.0    Microsoft.PowerShell.Management
Cmdlet          Set-Location        3.1.0.0    Microsoft.PowerShell.Management

CommandType     Name                Version    Source
-----------     ----                -------    ------
Alias           pwd -> Get-Location

Alias           cat -> Get-Content
```

`pwd` é `Get-Location` e `cat` é `Get-Content`. `Push-Location` e `Pop-Location` guardam e restauram pastas numa pilha; não são usados no curso, mas agora você sabe que existem.

### Desafio

```powershell
ls ~\Documents *.docx -Recurse
Get-ChildItem -Path ~\Documents -Filter *.docx -Recurse
```

As duas listagens são idênticas. Na forma curta, `~\Documents` ocupa a posição do `-Path` e `*.docx` a do `-Filter`. Se a sua pasta Documentos estiver no OneDrive, troque `~\Documents` por `~\OneDrive\Documentos` (capítulo 1.2, exercício desafio).

---

## 1.2 Navegar entre pastas

### Básico

Depois do capítulo 1.3, o curso mora em `~\cursos\curso-ia`. Digitando `cd cur` + Tab, `cur` + Tab, `qu` + Tab:

```powershell
cd ~
cd .\cursos\curso-ia\quizzes\
pwd
cd ~
```

Saída esperada do `pwd`:

```text
Path
----
C:\Users\gusta\cursos\curso-ia\quizzes
```

Se você fez o exercício antes de mover o curso, o caminho é `~\Downloads\curso-ia\quizzes`. A volta para a home é `cd ~` (no PowerShell 7, `cd` sozinho também serve).

### Intermediário

Partindo de `~\cursos\curso-ia\site` (ou `~\Downloads\curso-ia\site`, se ainda não moveu):

```powershell
cd ..\..\..\Documents
cd ~\Documents
```

São 3 `..`: `site` sobe para `curso-ia` (1), `curso-ia` sobe para `cursos` ou `Downloads` (2), e daí para `C:\Users\gusta` (3). Só então entra em `Documents`. O absoluto é mais curto e funciona de qualquer lugar.

### Desafio

```powershell
ls ~ -Directory
ls ~\OneDrive -Directory
Test-Path ~\Documents
Test-Path ~\OneDrive\Documentos
Test-Path ~\OneDrive\Documents
```

Interpretação: se `~\OneDrive\Documentos` (ou `Documents`) responder `True` e tiver os seus arquivos, a pasta Documentos está sendo sincronizada pelo OneDrive. Uma confirmação definitiva é `[Environment]::GetFolderPath('MyDocuments')`, que devolve o caminho real que o Windows usa para Documentos:

```text
C:\Users\gusta\OneDrive\Documentos
```

(ou `C:\Users\gusta\Documents`, se não estiver no OneDrive).

---

## 1.3 Criar, copiar, mover, renomear e apagar

### Básico

```powershell
cd ~\treino-terminal
mkdir trabalhos
mv trabalho-econometria-*.docx trabalhos\
rm trabalhos\trabalho-econometria-v1.docx
ls trabalhos
```

Saída esperada do último comando:

```text
    Diretório: C:\Users\gusta\treino-terminal\trabalhos


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a----        18/12/2026     10:31             65 trabalho-econometria-v2.docx
```

O curinga `trabalho-econometria-*.docx` pegou as duas versões de uma vez.

### Intermediário

```powershell
cd ~\treino-terminal
New-Item -ItemType Directory -Path dados\bcb\brutos, dados\bcb\tratados
mv dados\bcb\selic-copom-2024-2025.csv dados\bcb\brutos\
cp dados\bcb\brutos\selic-copom-2024-2025.csv dados\bcb\tratados\selic-meta.csv
rm selic-backup.csv
ls dados -Recurse
```

Saída esperada do `ls dados -Recurse` (datas e horas serão as suas):

```text
    Diretório: C:\Users\gusta\treino-terminal\dados


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----        18/12/2026     10:40                bcb
d-----        18/12/2026     10:31                ibge


    Diretório: C:\Users\gusta\treino-terminal\dados\bcb


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----        18/12/2026     10:40                brutos
d-----        18/12/2026     10:40                tratados


    Diretório: C:\Users\gusta\treino-terminal\dados\bcb\brutos


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a----        18/12/2026     10:31            380 selic-copom-2024-2025.csv


    Diretório: C:\Users\gusta\treino-terminal\dados\bcb\tratados


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a----        18/12/2026     10:31            380 selic-meta.csv


    Diretório: C:\Users\gusta\treino-terminal\dados\ibge


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a----        18/12/2026     10:31            189 ibge-ipca-2024.csv
```

Repare: o `cp` com um nome de arquivo no destino copia **e** dá o nome novo numa tacada só. Os dois CSV da Selic têm 380 bytes: são cópias idênticas.

### Desafio

```powershell
cd ~\treino-terminal
Set-Content aulas\indice.txt 'Macroeconomia II: política monetária' -Encoding UTF8
Add-Content aulas\indice.txt 'Econometria: regressão linear' -Encoding UTF8
Add-Content aulas\indice.txt 'Microeconomia: teoria do consumidor' -Encoding UTF8
Get-Content aulas\indice.txt
code aulas\indice.txt
```

Saída esperada do `Get-Content`:

```text
Macroeconomia II: política monetária
Econometria: regressão linear
Microeconomia: teoria do consumidor
```

E o VS Code abre o arquivo com "política" e "regressão" escritos certo. Sem o `-Encoding UTF8`, no Windows PowerShell 5.1, o VS Code mostraria `pol�tica` e `regress�o`.

Para renomear, digite `Rename-Item .\aulas\notas` e aperte Tab até aparecer o arquivo com espaços. O Tab escreve as aspas sozinho:

```powershell
Rename-Item '.\aulas\notas de aula micro.txt' notas-micro-aula01.txt
ls aulas -Name
```

Saída esperada:

```text
indice.txt
notas-econometria-aula03.txt
notas-financas-aula01.txt
notas-macro-aula01.txt
notas-macro-aula02.txt
notas-micro-aula01.txt
```

`-Name` faz o `ls` mostrar só os nomes.

---

## 1.4 Ler arquivos

### Básico

```powershell
cd ~\treino-terminal
Get-Content dados\ibge\ibge-ipca-2024.csv -Head 1
Get-Content dados\ibge\ibge-ipca-2024.csv -Tail 3
Get-Content dados\ibge\ibge-ipca-2024.csv | Measure-Object -Line
```

Saída esperada:

```text
mes;ipca_mensal
2024-10;0,56
2024-11;0,39
2024-12;0,52

Lines Words Characters Property
----- ----- ---------- --------
   13
```

13 linhas: 1 cabeçalho e 12 meses de 2024.

### Intermediário

```powershell
Select-String -Path log-download-bcb.txt -Pattern 'ERRO' | Select-Object -First 2
```

Saída esperada:

```text
log-download-bcb.txt:100:2025-12-10 09:01:39 ERRO  linha 100  falha ao baixar a série 432 do SGS (tempo esgotado)
log-download-bcb.txt:200:2025-12-10 09:03:19 ERRO  linha 200  falha ao baixar a série 432 do SGS (tempo esgotado)
```

Os dois primeiros erros estão nas linhas 100 e 200 (o número depois do primeiro `:`).

### Desafio

Se você fez o exercício intermediário do 1.3, o CSV está em `dados\bcb\brutos`; ajuste o caminho.

```powershell
(Select-String -Path dados\bcb\selic-copom-2024-2025.csv -Pattern '/2024').Count
```

Saída esperada:

```text
8
```

São as reuniões 260 a 267. Com `-Pattern '2024'` (sem a barra) também daria 8 aqui, porque nenhum número de reunião contém "2024". Mas o padrão procura o texto em **qualquer lugar** da linha. Se um dia a coluna `reuniao` tivesse o número 2024, ou se um valor fosse `12,024`, a linha seria contada por engano. A barra (`/2024`) amarra a busca ao formato da data.

---

## 1.5 Variáveis de ambiente e PATH

### Básico

```powershell
$env:Path -split ';' | Select-String 'Git'
```

Saída esperada (a linha e o número variam):

```text
C:\Program Files\Git\cmd
```

Para saber a **posição**, numere as linhas:

```powershell
$lista = $env:Path -split ';'
for ($i = 0; $i -lt $lista.Count; $i++) { '{0,2}  {1}' -f ($i + 1), $lista[$i] }
```

O laço `for` imprime cada pasta com o número da posição na frente. No exemplo do capítulo, `C:\Program Files\Git\cmd` aparece na posição 6.

### Intermediário

```powershell
Get-Command ls, mkdir, Get-Date, node, claude
```

Saída esperada (versões e caminhos variam):

```text
CommandType     Name          Version    Source
-----------     ----          -------    ------
Alias           ls -> Get-ChildItem
Function        mkdir
Cmdlet          Get-Date      3.1.0.0    Microsoft.PowerShell.Utility
Application     node.exe      26.0.0.0   C:\Program Files\nodejs\node.exe
Application     claude.exe    0.0.0.0    C:\Users\gusta\.local\bin\claude.exe
```

| Comando | Tipo | De onde vem |
| --- | --- | --- |
| `ls` | Alias | Aponta para `Get-ChildItem` |
| `mkdir` | Função | Função do PowerShell que chama `New-Item -ItemType Directory` |
| `Get-Date` | Cmdlet | Módulo `Microsoft.PowerShell.Utility` |
| `node` | Programa | Pasta do Node no PATH |
| `claude` | Programa | Pasta do Claude Code no PATH |

### Desafio

```powershell
$env:SELIC_META = '15,00'
"A meta Selic é $env:SELIC_META% ao ano"
```

Saída esperada:

```text
A meta Selic é 15,00% ao ano
```

As aspas duplas substituem `$env:SELIC_META` pelo valor. Um script Python aberto em outra janela não enxerga a variável porque `$env:` muda só a cópia das variáveis **desta** sessão; cada janela recebe a sua cópia ao abrir, e a outra janela foi aberta sem ela.

---

## 1.6 Política de execução de scripts

### Básico

```powershell
Get-ExecutionPolicy -List
```

Saída esperada depois do capítulo:

```text
        Scope ExecutionPolicy
        ----- ---------------
MachinePolicy       Undefined
   UserPolicy       Undefined
      Process       Undefined
  CurrentUser    RemoteSigned
 LocalMachine       Undefined
```

A política efetiva é `RemoteSigned` e vem do escopo `CurrentUser`, o primeiro definido lendo de cima para baixo. (No PowerShell 7, `LocalMachine` também aparece como `RemoteSigned`; a efetiva é a mesma.)

### Intermediário

Numa janela nova:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Restricted
cd ~\cursos\curso-ia
.\exercicios\m01\criar-bagunca.ps1
```

Saída esperada: o erro "...não pode ser carregado porque a execução de scripts foi desabilitada neste sistema...". No 5.1 pode aparecer antes a confirmação "Alteração da Política de Execução"; responda `S`.

Depois de fechar e abrir outra janela, o mesmo `.\exercicios\m01\criar-bagunca.ps1` roda (e avisa que a pasta já existe). Explicação: o escopo `Process` vale só para aquela sessão e tem prioridade sobre `CurrentUser`. Ao fechar a janela, ele some, e volta a valer o `RemoteSigned` do `CurrentUser`.

### Desafio

```powershell
cd ~\treino-terminal
Set-Content ola.ps1 "Write-Output 'Olá, Copom!'" -Encoding UTF8
.\ola.ps1
```

Saída esperada:

```text
Olá, Copom!
```

Ele roda com `RemoteSigned` porque foi criado no seu computador: não tem a marca da web. Se o mesmo arquivo chegasse por e-mail e fosse salvo pelo navegador ou pelo Outlook, ele teria a marca, e o `RemoteSigned` o bloquearia com "...não está assinado digitalmente...". Para rodar, seria preciso ler o conteúdo e, confiando, usar `Unblock-File .\ola.ps1`.

Detalhe de codificação: se você criou o arquivo no PowerShell 7 e rodar no 5.1, o "á" pode aparecer errado, porque o `-Encoding UTF8` do 7 não grava a marca de UTF-8 no início do arquivo. No 7, use `-Encoding utf8BOM` quando o script também for rodar no 5.1.

---

## 1.7 Lendo mensagens de erro

### Básico

```powershell
cd ~\treino-terminal\dados\bacen
```

Saída esperada:

```text
cd : Não é possível localizar o caminho 'C:\Users\gusta\treino-terminal\dados\bacen' porque ele não
existe.
No linha:1 caractere:1
+ cd ~\treino-terminal\dados\bacen
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : ObjectNotFound: (C:\Users\gusta...in\dados\bacen:String) [Set-Location], ItemNotFoundException
    + FullyQualifiedErrorId : PathNotFound,Microsoft.PowerShell.Commands.SetLocationCommand
```

- Cmdlet que reclamou: `Set-Location` (aparece entre colchetes no `CategoryInfo` e no fim do `FullyQualifiedErrorId`; a primeira linha mostra `cd` porque foi o que você digitou).
- Categoria: `ObjectNotFound`.
- `FullyQualifiedErrorId`: `PathNotFound,Microsoft.PowerShell.Commands.SetLocationCommand`.

A pasta certa é `dados\bcb`.

### Intermediário

```powershell
pyton
Get-Content inexistente.txt
ls -la
$Error[2].Exception.Message
```

Saída esperada da última linha:

```text
O termo 'pyton' não é reconhecido como nome de cmdlet, função, arquivo de script ou programa operável. Verifique a grafia do nome ou, se um caminho tiver sido incluído, veja se o caminho está correto e tente novamente.
```

O mais recente é `$Error[0]` (o `ls -la`), o anterior é `$Error[1]` (o `Get-Content`) e o primeiro dos três é `$Error[2]` (o `pyton`). Se você já tinha outros erros na sessão, eles estão em `$Error[3]` em diante.

### Desafio

```powershell
cd ~\treino-terminal
New-Item -ItemType Directory atas
```

Saída esperada (início):

```text
New-Item : Já existe um item com o nome especificado C:\Users\gusta\treino-terminal\atas.
```

Pedido de ajuda no formato do capítulo:

```text
Objetivo: garantir que a pasta atas exista dentro de treino-terminal.
Ambiente: Windows PowerShell 5.1, pasta C:\Users\gusta\treino-terminal.
Comando: New-Item -ItemType Directory atas
Erro completo:
[todo o texto vermelho, até o FullyQualifiedErrorId]
O que já tentei: rodei ls e vi que a pasta atas aparece na lista.
```

Duas soluções:

1. Se o objetivo é só garantir que a pasta exista, use `-Force`, que não reclama e devolve a pasta existente (sem apagar o conteúdo):

```powershell
New-Item -ItemType Directory atas -Force
```

2. Se o objetivo é criar uma pasta **nova**, escolha outro nome, ou teste antes:

```powershell
if (!(Test-Path atas)) { New-Item -ItemType Directory atas }
```

---

## 1.8 Atalhos e produtividade

### Básico

Aperte Ctrl+R e digite `ERRO`. Deve aparecer:

```text
(Select-String -Path log-download-bcb.txt -Pattern 'ERRO').Count
```

Confira que está em `~\treino-terminal` e aperte Enter. A saída é `12`. Depois:

```powershell
Get-History
```

O `Id` é o número na frente do comando. Ele varia; se o comando foi achado num histórico de outro dia, ele só entra no `Get-History` depois que você o executa nesta janela.

### Intermediário

```powershell
ls ~\treino-terminal\aulas | Sort-Object LastWriteTime -Descending | Select-Object Name, LastWriteTime
```

Saída esperada (horários serão os seus; o mais recente fica em cima):

```text
Name                         LastWriteTime
----                         -------------
indice.txt                   18/12/2026 10:45:12
notas-financas-aula01.txt    18/12/2026 10:32:40
notas-micro-aula01.txt       18/12/2026 10:31:05
notas-econometria-aula03.txt 18/12/2026 10:31:05
notas-macro-aula01.txt       18/12/2026 10:31:05
notas-macro-aula02.txt       18/12/2026 10:31:05
```

(`Rename-Item` não muda a data de modificação; por isso o arquivo de micro aparece com o horário em que o script o criou.)

### Desafio

Acrescente ao perfil (`notepad $PROFILE`):

```powershell
function selic {
    Get-ChildItem "$HOME\treino-terminal" -Recurse -Filter 'selic-copom-*.csv' |
        Select-Object -First 1 |
        Get-Content -Tail 3
}
```

Salve, recarregue e teste:

```powershell
. $PROFILE
cd ~\cursos\curso-ia
selic
```

Saída esperada:

```text
273;17/09/2025;15,00
274;05/11/2025;15,00
275;10/12/2025;15,00
```

Como funciona: `Get-ChildItem -Recurse -Filter` acha o CSV onde quer que ele esteja (na raiz de `dados\bcb` ou em `brutos`); `Select-Object -First 1` garante um arquivo só; e o `Get-Content` recebe o arquivo pelo pipe e mostra as 3 últimas linhas. A linha pode terminar com `|` e continuar na de baixo: isso deixa o perfil mais legível.
