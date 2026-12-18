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

