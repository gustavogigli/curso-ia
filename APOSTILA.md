Apostila do **Curso de IA: do zero ao avançado**. Este arquivo é a fonte única de todo o texto do curso; o site de estudo (`site/index.html`) é gerado a partir dele.

| Bloco | Módulos |
| --- | --- |
| A. Fundação | 0. Preparando o computador · 1. Terminal · 2. Git e GitHub |
| B. Entendendo a IA | 3 a 6 (em breve) |
| C. Agentes | 7 a 9 (em breve) |
| D. Fundamentos técnicos | 10 a 12 (em breve) |
| E. Avançado | 13 e 14 (em breve) |

Cada capítulo segue o mesmo roteiro: por que isso importa, analogia, conceito, exemplo numérico, mão na massa, erros comuns, exercícios, quiz, resumo e para ir além. Todo código vem com a caixa **Lendo o código**, que explica o mínimo para você entender e rodar.


# Módulo 0. Preparando o computador
<!-- bloco: A -->

Este módulo deixa o seu Windows pronto para o resto do curso. Ao final, você vai saber ler um caminho como `C:\Users\gusta\Downloads\curso-ia`, abrir o PowerShell em qualquer pasta, ter Git, VS Code, Node.js, Python e Claude Code instalados e funcionando, e vai rodar um script que confere tudo de uma vez e imprime OK ou FALTANDO para cada ferramenta. Ainda não há programação: cada comando é explicado parte por parte. Conte com 3 a 4 horas no total, sendo boa parte esperando downloads e instaladores; faça um capítulo por vez e não pule o 0.6, porque o módulo 1 parte do princípio de que a verificação passou.


## 0.1 Arquivos, pastas e caminhos

### Por que isso importa

Todo comando que você vai digitar no curso fala de arquivos e pastas: "rode este script", "abra esta pasta", "salve o CSV do Banco Central aqui". Se você não souber ler e escrever um caminho, cada passo vira tentativa e erro. Este capítulo é só Explorador de Arquivos: nada de terminal ainda.

### Analogia

> [!TIP]
> Um caminho é um **endereço postal**. "Brasil, SP, São Paulo, Rua Quatá, 300, sala 12" vai do geral para o específico, e cada vírgula separa um nível. No Windows, `C:\Users\gusta\Documents\Insper\lista-03.pdf` faz o mesmo: disco `C:`, depois a pasta `Users`, depois `gustavo`, e assim por diante até o arquivo. A barra invertida `\` faz o papel da vírgula.
>
> Um endereço completo funciona de qualquer lugar do mundo (caminho **absoluto**). Já "a sala ao lado" só faz sentido se você souber onde está agora (caminho **relativo**).

### Conceito

**1. Arquivo, pasta e disco.** Um arquivo guarda dados (uma lista de exercícios, uma planilha da Selic). Uma pasta (em inglês, *folder* ou *directory*, "diretório") guarda arquivos e outras pastas. Tudo isso mora num disco, que o Windows chama por uma letra: quase sempre `C:`.

**2. A pasta do usuário.** Cada pessoa que usa o Windows tem uma pasta própria dentro de `C:\Users`. A sua é algo como `C:\Users\gusta`. O nome exato depende de como a conta foi criada: com conta Microsoft, o Windows costuma usar as primeiras letras do e-mail (por exemplo `gusta`). Descubra o seu no passo 2 da Mão na massa e use-o no lugar de `gustavo` em todo o curso.

Dentro dela ficam as pastas que você já conhece. Repare que o Explorador mostra nomes em português, mas o nome real no disco é em inglês:

| O Explorador mostra | Caminho real |
| --- | --- |
| Área de Trabalho | `C:\Users\gusta\Desktop` |
| Documentos | `C:\Users\gusta\Documents` |
| Downloads | `C:\Users\gusta\Downloads` |
| Imagens | `C:\Users\gusta\Pictures` |

No terminal você digita o nome real (`Documents`), não o traduzido. Existe também um apelido para a pasta do usuário: `%USERPROFILE%` no Explorador e no CMD, `$env:USERPROFILE` no PowerShell. Os dois viram `C:\Users\gusta`.

**3. Caminho absoluto e relativo.**

| Tipo | Exemplo | Começa com | Depende de onde você está? |
| --- | --- | --- | --- |
| Absoluto | `C:\Users\gusta\Documents\Insper` | a letra do disco | Não |
| Relativo | `Insper\econometria` | um nome de pasta | Sim |
| Relativo com `..` | `..\macro` | `..` (a pasta de cima) | Sim |
| Relativo com `.` | `.\verificar-ambiente.ps1` | `.` (a pasta atual) | Sim |

Se você está em `C:\Users\gusta\Documents\Insper\econometria`, então `..\macro` significa `C:\Users\gusta\Documents\Insper\macro`: suba um nível e entre em `macro`.

**4. Barra invertida versus barra normal.** O Windows usa `\` (barra invertida, em inglês *backslash*). Internet, Linux, Mac e o Git Bash usam `/` (barra normal, *slash*): repare no endereço `https://github.com/...`. O PowerShell aceita as duas, mas neste curso você vai escrever `\` no Windows e `/` em URLs e no Git Bash.

**5. Extensão de arquivo.** É o final do nome depois do último ponto: `.pdf`, `.csv`, `.xlsx`, `.py`, `.ps1`. É ela que diz ao Windows qual programa abre o arquivo. O Explorador esconde as extensões por padrão, e isso engana: um arquivo chamado `relatorio.pdf.txt` aparece como `relatorio.pdf` e parece um PDF, mas é texto. Programadores sempre deixam as extensões visíveis.

**6. Itens ocultos.** Algumas pastas existem mas não aparecem, como `AppData` dentro da sua pasta de usuário e `.git` dentro de um repositório. Você pode mandar o Explorador mostrá-las.

**7. OneDrive.** O OneDrive copia para a nuvem tudo o que está dentro de `C:\Users\gusta\OneDrive`. No Windows 11 ele costuma oferecer "backup" das pastas Área de Trabalho, Documentos e Imagens, e aí elas mudam de lugar: Documentos passa a ser `C:\Users\gusta\OneDrive\Documentos` (ou `OneDrive\Documents`). Para trabalhos do Insper em Word e Excel, isso é ótimo. Para **repositórios Git** (pastas de projeto com histórico, como o `curso-ia`), é ruim:

- O Git grava centenas de arquivos pequenos dentro da pasta oculta `.git` a cada operação. O OneDrive tenta sincronizar cada um, ao mesmo tempo em que o Git ainda está escrevendo.
- Ambientes Python e pastas de pacotes do Node.js têm milhares de arquivos que não precisam de backup (você recria com um comando).
- Há relatos de repositórios corrompidos por sincronização (veja o link no Para ir além). O backup de código, no curso, é o GitHub (módulo 2), não o OneDrive.

Por isso, no capítulo 1.3, você vai mover o curso para `C:\Users\gusta\cursos\curso-ia`, fora do OneDrive.

**8. Bons nomes.** Para pastas de projeto, prefira letras minúsculas, sem acento e sem espaço, com hífen no lugar do espaço: `macro-ii`, `dados-bcb`, `2026-2`. Espaço obriga a usar aspas no terminal; acento às vezes vira caractere estranho em ferramentas antigas. Os caracteres `\ / : * ? " < > |` são proibidos em nomes no Windows.

### Exemplo numérico

**Profundidade de um caminho.** Profundidade é quantas pastas existem entre o disco e o arquivo. Em

```text
C:\Users\gusta\Documents\Insper\2026-2\econometria\listas\lista-03-regressao-multipla.pdf
```

> [!NOTE]
> **Lendo o código**
> - `C:\`: o disco C, a "raiz" de tudo.
> - `Users\gusta\`: a pasta do usuário (nível 1 e 2).
> - `Documents\Insper\2026-2\econometria\listas\`: mais 5 níveis, do geral para o específico.
> - `lista-03-regressao-multipla.pdf`: o arquivo; `.pdf` é a extensão.

há 7 pastas (`Users`, `gustavo`, `Documents`, `Insper`, `2026-2`, `econometria`, `listas`), então a profundidade é 7. Conte também as barras invertidas: são 8, uma a mais que as pastas, porque a primeira vem logo depois de `C:`.

**O limite de 260 caracteres.** A documentação do Windows define `MAX_PATH` = 260 caracteres para um caminho, contando `C:\`, o resto do caminho e um caractere invisível de término. Na prática, sobram **259 caracteres visíveis**. Programas modernos podem passar disso se o Windows estiver configurado, mas muitas ferramentas ainda quebram. A folga de um caminho é:

$$
\text{folga} = 259 - L
$$

onde $`L`$ é o número de caracteres do caminho.

| Caminho | $`L`$ | Profundidade | Folga |
| --- | --- | --- | --- |
| `C:\Users\gusta\Documents\Insper\2026-2\econometria\listas\lista-03-regressao-multipla.pdf` | 91 | 7 | 259 − 91 = 168 |
| `C:\Users\gusta\OneDrive\Documentos\Faculdade\Insper\3o semestre\Econometria I\Listas de exercicios\Lista 3 - Regressao multipla (versao final corrigida).pdf` | 158 | 9 | 259 − 158 = 101 |

O mesmo arquivo, com nomes longos e mais níveis, perdeu 67 caracteres de folga. Agora pense na pasta base de um projeto. Um projeto em Node.js cria pastas aninhadas como `node_modules\@escopo\pacote\node_modules\outro\dist\esm\utils\...`; um único arquivo lá dentro pode ter 110 caracteres só da pasta do projeto para baixo.

| Pasta base do projeto | Comprimento | Folga para o que vem dentro |
| --- | --- | --- |
| `C:\Users\gusta\cursos\curso-ia` | 32 | 259 − 32 = 227 |
| `C:\Users\gusta\OneDrive\Documentos\Faculdade\Cursos online\curso-ia` | 69 | 259 − 69 = 190 |

Com 110 caracteres internos, o primeiro caso chega a 142 (folga de 117); o segundo, a 179 (folga de 80). Pastas base curtas e fora do OneDrive são uma margem de segurança barata.

### Mão na massa

**1. Mostre as extensões e os itens ocultos.**

1. Abra o Explorador de Arquivos (ícone de pasta na barra de tarefas, ou tecla `Windows` + `E`).
2. Na barra de cima, clique em **Exibir** > **Mostrar** > **Extensões de nomes de arquivos**.
3. No mesmo menu, clique em **Itens ocultos**.

**O que você deve ver:**

```text
Os arquivos passam a mostrar o final do nome: "site\index.html" em vez de "index",
"Lista1.pdf" em vez de "Lista1". Pastas antes invisíveis, como AppData na sua
pasta de usuário e .git dentro de Downloads\curso-ia, aparecem com o ícone mais claro.
```

**2. Descubra o nome da sua pasta de usuário.**

1. No Explorador, clique na barra de endereço (a faixa de cima que mostra onde você está).
2. Apague o que estiver lá, digite o texto abaixo e aperte `Enter`.

```text
%USERPROFILE%
```

> [!NOTE]
> **Lendo o código**
> - `%USERPROFILE%`: uma variável de ambiente (um "apelido" que o Windows guarda). Os sinais de `%` dizem "troque isto pelo valor". O valor é o caminho da sua pasta de usuário.

3. Clique de novo na barra de endereço para ver o caminho em texto.

**O que você deve ver:**

```text
C:\Users\gusta
```

Se aparecer outro nome (por exemplo `C:\Users\gusta`), anote: é ele que você vai usar no curso.

**3. Veja se suas pastas estão no OneDrive.**

1. No painel esquerdo do Explorador, clique em **Documentos**.
2. Clique na barra de endereço.

**O que você deve ver** (uma das duas):

```text
C:\Users\gusta\Documents
C:\Users\gusta\OneDrive\Documentos
```

A primeira significa que Documentos está fora do OneDrive. A segunda, que o backup de pastas do OneDrive está ligado. Os dois casos servem para seus arquivos do Insper; só não crie projetos de programação ali.

**4. Encontre o curso e copie o caminho.**

1. Abra **Downloads** e localize a pasta `curso-ia`.
2. Clique nela com o botão direito e escolha **Copiar como caminho** (ou selecione e aperte `Ctrl` + `Shift` + `C`).
3. Abra o Bloco de Notas e cole com `Ctrl` + `V`.

**O que você deve ver:**

```text
"C:\Users\gusta\Downloads\curso-ia"
```

As aspas vêm junto de propósito: se o caminho tiver espaço, o terminal precisa delas.

**5. Monte a estrutura das disciplinas e dos dados.** Dentro de Documentos, crie (botão direito > **Novo** > **Pasta**) esta árvore:

```text
Documents\
└── insper\
    └── 2026-2\
        ├── econometria\
        ├── macro-ii\
        └── micro-ii\
```

> [!NOTE]
> **Lendo o código**
> - Cada linha é uma pasta; o recuo mostra quem está dentro de quem.
> - `├──` e `└──` são só desenho: "este item está dentro da pasta de cima".
> - `2026-2`: semestre no formato ano-semestre, que fica em ordem cronológica quando o Explorador ordena por nome.

Depois, direto na sua pasta de usuário (`%USERPROFILE%`), crie `dados\bcb\selic` e `dados\bcb\ipca`. Essas pastas vão receber séries do Banco Central nos módulos de Python.

**O que você deve ver:** ao clicar na barra de endereço dentro de `econometria`:

```text
C:\Users\gusta\Documents\insper\2026-2\econometria
```

(ou o equivalente com `OneDrive\Documentos`, conforme o passo 3).

**6. Teste um caminho relativo de cabeça.** Você está em `C:\Users\gusta\Documents\insper\2026-2\econometria`. Para onde leva `..\macro-ii`? E `..\..\..\..\dados\bcb`? Confira a resposta digitando o caminho absoluto correspondente na barra de endereço. (Respostas: `C:\Users\gusta\Documents\insper\2026-2\macro-ii` e `C:\Users\gusta\dados\bcb`.) Se seus Documentos estão no OneDrive, o segundo caminho precisa de um `..\` a mais, porque há um nível extra (`OneDrive`).

### Erros comuns

| Mensagem ou sintoma | Causa | Como resolver |
| --- | --- | --- |
| O arquivo "dados.csv" abre no Bloco de Notas como texto estranho, ou não abre no Excel | O nome real é `dados.csv.txt`; a extensão estava escondida | Ligue **Exibir > Mostrar > Extensões de nomes de arquivos** e renomeie |
| Ao renomear, aparece "Se você alterar a extensão de nome de arquivo, o arquivo poderá ficar inutilizável" | Você mudou o que vem depois do último ponto | Clique **Sim** só se for proposital (por exemplo `.txt` para `.csv` de um arquivo que é CSV) |
| "O nome do arquivo não pode conter nenhum dos seguintes caracteres" | Usou `\ / : * ? " < > \|` no nome | Troque por hífen ou sublinhado |
| No terminal, um caminho com espaço dá erro ou abre a pasta errada | Espaço separa palavras no terminal | Coloque o caminho entre aspas, ou evite espaço em nomes de pasta |
| "O caminho de destino é muito longo" ao copiar ou extrair um ZIP | O caminho final passou de 259 caracteres | Extraia numa pasta base curta, como `C:\Users\gusta\cursos` |
| Você procura `Documentos` digitando no terminal e não acha | No disco a pasta se chama `Documents` | Use o nome real (tabela do Conceito) |
| Ícone de nuvem ou setas azuis nos arquivos de um projeto; Git lento ou com erro estranho | O projeto está dentro do OneDrive | Mova o projeto para fora (o 1.3 faz isso com o curso) |

### Exercícios

Soluções em [`exercicios/m00/solucoes.md`](exercicios/m00/solucoes.md).

1. **Básico.** Crie, pelo Explorador, as pastas da sua grade atual dentro de `Documents\insper\2026-2` (uma por disciplina, em minúsculas e sem acento). Copie o caminho de uma delas com **Copiar como caminho** e cole num arquivo `caminhos.txt` dentro de `insper`. Entregue: o conteúdo de `caminhos.txt`.
2. **Intermediário.** Na pasta `dados\bcb\selic`, crie pelo Bloco de Notas um arquivo `selic.txt` com a linha `data;meta_selic` e salve. Com as extensões visíveis, renomeie para `selic.csv` e confirme o aviso. Clique duas vezes: qual programa abre agora? Entregue: o nome do programa e uma frase explicando por que mudou.
3. **Desafio.** Calcule o comprimento $`L`$, a profundidade e a folga até 259 do caminho absoluto do arquivo `selic.csv` do exercício 2. Depois escreva o caminho relativo que leva de `C:\Users\gusta\Documents\insper\2026-2\econometria` até esse arquivo. Entregue: os três números e o caminho relativo.

### Quiz

Faça o quiz do capítulo 0.1 no site (aba Quiz) ou leia as perguntas em `quizzes/m00.json`.

### Resumo

| Conceito | Em uma linha |
| --- | --- |
| Caminho | Endereço de um arquivo, do disco até o nome, separado por `\` |
| Pasta do usuário | `C:\Users\<seu nome>`, apelido `%USERPROFILE%` ou `$env:USERPROFILE` |
| Absoluto | Começa com `C:\`; funciona de qualquer lugar |
| Relativo | Depende da pasta atual; `.` é aqui, `..` é a pasta de cima |
| `\` e `/` | `\` no Windows; `/` em URLs, Linux, Mac e Git Bash |
| Extensão | Final do nome (`.csv`, `.py`); deixe sempre visível |
| Limite | 260 com o término invisível, ou seja, 259 caracteres visíveis |
| OneDrive | Bom para documentos; evite para repositórios Git |

### Para ir além

- [Limite de tamanho de caminho (Microsoft Learn, em inglês)](https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation): a definição oficial de `MAX_PATH` e como o Windows 10/11 permite caminhos longos.
- [Nomes de arquivos, caminhos e namespaces (Microsoft Learn, em inglês)](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file): os caracteres proibidos em nomes, o `\` como separador e o significado de `.` e `..` em caminhos relativos.
- [Extensões de nome de arquivo comuns no Windows (Suporte Microsoft)](https://support.microsoft.com/en-us/windows/common-file-name-extensions-in-windows-da4a4430-8e76-89c5-59f7-1cdbbc75cb01): o passo **Exibir > Mostrar > Extensões de nomes de arquivos** e uma lista de extensões.
- [Relato "OneDrive is corrupting my Git repositories" (Microsoft Tech Community, em inglês)](https://techcommunity.microsoft.com/discussions/onedriveforbusiness/onedrive-is-corrupting-my-git-repositories/3898283): exemplo real de repositório que deixou de funcionar depois de sincronizado pelo OneDrive.


## 0.2 Abrindo o PowerShell e o Windows Terminal

### Por que isso importa

Instalar ferramentas, rodar Python, usar Git e conversar com o Claude Code: tudo começa numa janela de texto com um cursor piscando. Se você souber abrir essa janela na pasta certa e ler o que ela mostra, metade dos erros de iniciante some antes de acontecer.

### Analogia

> [!TIP]
> Pense num **balcão de atendimento** de banco. O balcão (o **terminal**) é só o lugar físico: tem vidro, microfone, vários guichês lado a lado. Quem entende o seu pedido é o **atendente** (o **shell**). O Windows tem dois atendentes: o PowerShell, moderno, e o CMD, antigo. Os dois podem atender no mesmo balcão, mas falam dialetos diferentes: um pedido que o PowerShell entende pode deixar o CMD confuso.

### Conceito

**1. Terminal versus shell.**

| Peça | O que faz | No seu Windows |
| --- | --- | --- |
| Terminal (em inglês *terminal*, "a janela") | Desenha a janela, as abas, as cores; recebe o que você digita | **Windows Terminal**, o padrão no Windows 11 desde a versão 22H2 |
| Shell ("interpretador de comandos") | Lê o comando, executa e devolve o resultado | **Windows PowerShell 5.1** (padrão), PowerShell 7, CMD |

O Windows Terminal abre, por padrão, uma aba de Windows PowerShell. Você pode abrir abas de CMD ou de PowerShell 7 ao lado, na mesma janela.

**2. O prompt.** Quando o PowerShell está pronto, ele mostra o **prompt** (o "convite" para você digitar):

```text
PS C:\Users\gusta>
```

> [!NOTE]
> **Lendo o código**
> - `PS`: você está no PowerShell. No CMD, essa sigla não aparece.
> - `C:\Users\gusta`: a **pasta atual** (em inglês *working directory*), onde os comandos vão agir. Caminhos relativos partem daqui.
> - `>`: fim do prompt. O que você digitar aparece depois dele.

Quando você abre o terminal pelo menu Iniciar, a pasta atual é a sua pasta de usuário. Quando abre pelo Explorador, numa pasta, ela é essa pasta.

**3. PowerShell 5.1, PowerShell 7 e CMD.**

| | Windows PowerShell 5.1 | PowerShell 7 | CMD (Prompt de Comando) |
| --- | --- | --- | --- |
| Já vem no Windows? | Sim | Não (instala à parte) | Sim |
| Programa | `powershell.exe` | `pwsh.exe` | `cmd.exe` |
| Base | .NET Framework | .NET moderno (a 7.6 usa .NET 10) | Nenhuma; herança do MS-DOS |
| Prompt | `PS C:\Users\gusta>` | `PS C:\Users\gusta>` | `C:\Users\gusta>` |
| No curso | Padrão: tudo funciona nele | Tudo funciona nele também | Só para reconhecer e evitar |

O PowerShell 7 não substitui o 5.1: os dois convivem lado a lado. O curso testa os comandos nos dois, então você não precisa instalar o 7 agora.

**4. Administrador.** Uma janela "como administrador" (em inglês *elevated*, "elevada") pode mexer em qualquer coisa do sistema: arquivos do Windows, programas de todos os usuários. Ela é reconhecível porque o título começa com **Administrador:** e a pasta inicial costuma ser `C:\WINDOWS\system32`. No curso você quase nunca precisa dela:

- Os instaladores que precisam de permissão pedem sozinhos, com a janela azul do Windows (Controle de Conta de Usuário, em inglês *UAC*). Você clica **Sim** ali, e o terminal continua comum.
- O Claude Code se instala sem administrador.
- Um erro digitado numa janela de administrador pode estragar o sistema; numa janela comum, o estrago fica limitado aos seus arquivos.
- Arquivos criados como administrador podem ficar "presos" depois, sem permissão para a sua conta normal editar.

Regra do curso: **nunca abra o terminal como administrador, a menos que um passo diga isso explicitamente.**

### Exemplo numérico

Repare quanto o prompt muda conforme a pasta atual, e como isso afeta um caminho relativo. O mesmo texto `.\verificar-ambiente.ps1` (o script que você vai rodar no 0.6) aponta para lugares diferentes:

| Prompt | Pasta atual | `.\verificar-ambiente.ps1` vira | Existe? |
| --- | --- | --- | --- |
| `PS C:\Users\gusta>` | `C:\Users\gusta` | `C:\Users\gusta\verificar-ambiente.ps1` | Não |
| `PS C:\Users\gusta\Downloads\curso-ia>` | a pasta do curso | `C:\Users\gusta\Downloads\curso-ia\verificar-ambiente.ps1` | Não |
| `PS C:\Users\gusta\Downloads\curso-ia\exercicios\m00>` | a pasta do módulo | `C:\Users\gusta\Downloads\curso-ia\exercicios\m00\verificar-ambiente.ps1` | Sim |

Um caminho relativo de 24 caracteres só funciona em 1 das 3 pastas. Por isso o hábito número 1 do terminal é: **leia o prompt antes de apertar Enter.** Ele diz onde você está.

O mesmo vale para a versão do PowerShell. No Windows 11 atualizado, o número de versão tem quatro partes, por exemplo `5.1.26100.7019`: 5 (maior), 1 (menor), 26100 (o *build*, número de compilação do Windows) e 7019 (revisão). Para o curso, só importa o primeiro número: 5 significa Windows PowerShell; 7 significa PowerShell 7.

### Mão na massa

**1. Abra o Windows Terminal pelo menu Iniciar.**

1. Aperte a tecla `Windows`, digite `terminal` e aperte `Enter`. (Alternativa: `Windows` + `X` e escolha **Terminal**. Não escolha **Terminal (Admin)**.)

**O que você deve ver:**

```text
Windows PowerShell
Copyright (C) Microsoft Corporation. Todos os direitos reservados.

Instale o PowerShell mais recente para obter novos recursos e aprimoramentos! https://aka.ms/PSWindows

PS C:\Users\gusta>
```

A aba de cima diz **Windows PowerShell**. O texto de boas-vindas pode variar um pouco; o que importa é a última linha, com `PS` e a sua pasta de usuário. Se aparecer um texto vermelho mencionando `profile.ps1`, veja Erros comuns.

**2. Descubra a versão do PowerShell.** Digite (ou cole com `Ctrl` + `V`) e aperte `Enter`:

```powershell
$PSVersionTable.PSVersion
```

> [!NOTE]
> **Lendo o código**
> - `$PSVersionTable`: uma variável que o próprio PowerShell cria com informações sobre ele. O `$` indica "variável".
> - `.PSVersion`: o ponto pega só uma parte da variável, a versão.

**O que você deve ver:**

```text
Major  Minor  Build  Revision
-----  -----  -----  --------
5      1      26100  7019
```

Os números de `Build` e `Revision` variam com a atualização do seu Windows. `Major` 5 e `Minor` 1 confirmam o Windows PowerShell 5.1.

**3. Peça a pasta atual.**

```powershell
Get-Location
```

> [!NOTE]
> **Lendo o código**
> - `Get-Location`: comando do PowerShell (em inglês *cmdlet*, "comandinho") no formato Verbo-Substantivo: "obter localização". Devolve a pasta atual, a mesma que o prompt mostra.

**O que você deve ver:**

```text
Path
----
C:\Users\gusta
```

**4. Visite o CMD e volte.** Digite `cmd` e aperte `Enter`. Isso abre o atendente antigo dentro do mesmo balcão.

```powershell
cmd
```

> [!NOTE]
> **Lendo o código**
> - `cmd`: roda o programa `cmd.exe`, o Prompt de Comando. Ele passa a atender nesta aba até você sair.

**O que você deve ver:**

```text
Microsoft Windows [versão 10.0.26100.7019]
(c) Microsoft Corporation. Todos os direitos reservados.

C:\Users\gusta>
```

Repare: o `PS` sumiu. Agora digite um comando que só o PowerShell conhece (é o começo do instalador do Claude Code, que você vai usar no 0.5):

```text
irm
```

> [!NOTE]
> **Lendo o código**
> - `irm`: apelido de `Invoke-RestMethod`, comando do PowerShell que baixa conteúdo da internet. O CMD não sabe o que é isso.

**O que você deve ver:**

```text
'irm' não é reconhecido como um comando interno
ou externo, um programa operável ou um arquivo em lotes.
```

Volte ao PowerShell:

```text
exit
```

> [!NOTE]
> **Lendo o código**
> - `exit`: encerra o shell atual (o CMD). Como ele foi aberto de dentro do PowerShell, você volta para o PowerShell.

**O que você deve ver:**

```text
PS C:\Users\gusta>
```

**5. Abra o terminal direto numa pasta pelo Explorador.**

1. No Explorador, vá até `Downloads`.
2. Clique com o botão direito na pasta `curso-ia` e escolha **Abrir no Terminal**. (Se não aparecer, clique em **Mostrar mais opções** e procure de novo.)

**O que você deve ver:** uma janela nova do Windows Terminal com o prompt

```text
PS C:\Users\gusta\Downloads\curso-ia>
```

Atalho alternativo: entre na pasta pelo Explorador, clique na barra de endereço, digite `powershell` e aperte `Enter`. Abre uma janela de PowerShell já naquela pasta.

**6. Conheça quatro teclas que você vai usar sempre.**

| Tecla | O que faz |
| --- | --- |
| `Ctrl` + `V` ou botão direito | Cola o texto copiado |
| Seta para cima | Traz de volta o comando anterior (histórico) |
| `Tab` | Completa nomes de comandos, pastas e arquivos |
| `Ctrl` + `C` | Interrompe um comando que travou ou demora demais |

Teste o `Tab`: no prompt de `curso-ia`, digite `Get-Loc` e aperte `Tab`. O PowerShell completa para `Get-Location`.

**7. Limpe a tela e feche.** `cls` limpa a tela (o histórico continua na seta para cima). Para fechar, digite `exit` ou feche a janela no X.

```powershell
cls
```

> [!NOTE]
> **Lendo o código**
> - `cls`: apelido de *clear screen*, "limpar a tela". Funciona no PowerShell e no CMD.

**O que você deve ver:** a janela fica vazia, só com o prompt na primeira linha.

### Erros comuns

| Mensagem ou sintoma | Causa | Como resolver |
| --- | --- | --- |
| Texto vermelho ao abrir, citando `profile.ps1` e "a execução de scripts foi desabilitada neste sistema" | Em algum momento o Anaconda rodou `conda init powershell`, que criou um script de perfil; o Windows bloqueia scripts por padrão | Por enquanto, ignore: o terminal funciona. O 1.6 resolve de vez |
| `'irm' não é reconhecido como um comando interno ou externo` | Você está no CMD, não no PowerShell | Digite `exit`, ou abra uma aba nova de PowerShell. Confira o `PS` no prompt |
| `The token '&&' is not a valid statement separator` | Você colou um comando de CMD no PowerShell 5.1 | Use a versão do comando para PowerShell |
| Prompt `PS C:\WINDOWS\system32>` e título "Administrador:" | Abriu **Terminal (Admin)** ou "Executar como administrador" | Feche e abra de novo sem administrador |
| Colou um comando e nada acontece | O comando está esperando o `Enter`, ou faltou o fim de uma aspa (aparece `>>`) | Aperte `Enter`; se aparecer `>>`, aperte `Ctrl` + `C` e cole de novo |
| Aspas "curvas" (“ ”) dão erro | O texto foi copiado de Word ou de um site que troca aspas | Redigite as aspas retas `"` no terminal |
| **Abrir no Terminal** não aparece no botão direito | Menu resumido do Windows 11 | Clique em **Mostrar mais opções**, ou use o atalho da barra de endereço (`powershell` + `Enter`) |

### Exercícios

Soluções em [`exercicios/m00/solucoes.md`](exercicios/m00/solucoes.md).

1. **Básico.** Abra o Terminal pelo menu Iniciar, rode `$PSVersionTable.PSVersion` e `Get-Location`. Entregue: os quatro números da versão e a pasta atual.
2. **Intermediário.** Pelo Explorador, abra o terminal na pasta `Documents\insper\2026-2\econometria` que você criou no 0.1, usando **Abrir no Terminal**. Depois abra de novo a mesma pasta usando o truque da barra de endereço. Entregue: o prompt exato das duas janelas e qual é o título da aba em cada uma.
3. **Desafio.** Na mesma aba, entre no CMD com `cmd`, rode `dir` e depois `irm`; volte com `exit` e rode `dir` e `irm` no PowerShell. Entregue: uma tabela dizendo o que cada comando fez em cada shell e uma frase explicando por que `dir` funciona nos dois e `irm` não.

### Quiz

Faça o quiz do capítulo 0.2 no site (aba Quiz) ou leia as perguntas em `quizzes/m00.json`.

### Resumo

| Conceito | Em uma linha |
| --- | --- |
| Terminal | A janela (Windows Terminal), com abas |
| Shell | Quem entende o comando: PowerShell 5.1, PowerShell 7 ou CMD |
| Prompt | `PS C:\pasta>`: shell e pasta atual; leia antes do Enter |
| PowerShell 5.1 | Já vem no Windows (`powershell.exe`); padrão do curso |
| PowerShell 7 | Opcional (`pwsh.exe`); convive com o 5.1 |
| CMD | Prompt sem `PS`; não entende `irm` |
| Abrir no Terminal | Botão direito na pasta, no Explorador |
| Administrador | Quase nunca; só quando um passo pedir |

### Para ir além

- [O que é o Windows Terminal (Microsoft Learn, em inglês)](https://learn.microsoft.com/en-us/windows/terminal/): a diferença entre o aplicativo de terminal e os shells que ele hospeda.
- [Windows Terminal passa a ser o padrão no Windows 11 (blog da Microsoft, em inglês)](https://devblogs.microsoft.com/commandline/windows-terminal-is-now-the-default-in-windows-11/): o que mudou na versão 22H2 e onde trocar o terminal padrão.
- [Diferenças entre Windows PowerShell 5.1 e PowerShell 7 (Microsoft Learn, em inglês)](https://learn.microsoft.com/en-us/powershell/scripting/whats-new/differences-from-windows-powershell): `powershell.exe` versus `pwsh.exe` e a base em .NET.
- [Instalar o PowerShell 7 no Windows (Microsoft Learn, em inglês)](https://learn.microsoft.com/en-us/powershell/scripting/install/install-powershell-on-windows): para quando quiser experimentar o 7; o comando é `winget install --id Microsoft.PowerShell --source winget`.
- [Guia de terminal para iniciantes do Claude Code (em inglês)](https://code.claude.com/docs/en/terminal-guide): como reconhecer PowerShell e CMD pelo prompt.

