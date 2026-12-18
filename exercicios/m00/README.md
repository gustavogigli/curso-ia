# Exercícios do Módulo 0. Preparando o computador

Os exercícios deste módulo são tarefas práticas no seu Windows: ainda não há programação. Faça na ordem dos capítulos. As soluções comentadas estão em [`solucoes.md`](solucoes.md); tente antes de abrir.

## Arquivos desta pasta

| Arquivo | Para que serve | Capítulo |
| --- | --- | --- |
| `verificar-ambiente.ps1` | Confere Git, Node.js, npm, Python, `py`, VS Code e Claude Code e imprime OK ou FALTANDO para cada um. Só lê; não muda nada | 0.6 |
| `criar-pasta-bagunca.ps1` | Cria `treino-m00\bagunca` na sua pasta de usuário com 14 arquivos vazios para o Claude Code organizar. Não apaga nada; se a pasta já existir, para | 0.5 (desafio) |
| `solucoes.md` | Soluções comentadas | todos |

Como rodar qualquer `.ps1` desta pasta (sem mudar a política de execução do Windows): abra o terminal em `exercicios\m00` e rode

```powershell
powershell -ExecutionPolicy Bypass -File .\nome-do-script.ps1
```

## Lista de exercícios

### [0.1 Arquivos, pastas e caminhos](../../APOSTILA.md#01-arquivos-pastas-e-caminhos)

| Nível | Tarefa | O que entregar |
| --- | --- | --- |
| Básico | Criar as pastas da grade em `Documents\insper\2026-2` e copiar o caminho de uma delas com **Copiar como caminho** | Conteúdo de `caminhos.txt` |
| Intermediário | Criar `selic.txt`, renomear para `selic.csv` com extensões visíveis e ver qual programa abre | Nome do programa e o porquê |
| Desafio | Calcular comprimento, profundidade e folga do caminho de `selic.csv`; escrever o caminho relativo a partir de `econometria` | Três números e um caminho relativo |

### [0.2 Abrindo o PowerShell e o Windows Terminal](../../APOSTILA.md#02-abrindo-o-powershell-e-o-windows-terminal)

| Nível | Tarefa | O que entregar |
| --- | --- | --- |
| Básico | Rodar `$PSVersionTable.PSVersion` e `Get-Location` | Versão e pasta atual |
| Intermediário | Abrir o terminal na pasta `econometria` por **Abrir no Terminal** e pela barra de endereço | Os dois prompts e o título das abas |
| Desafio | Comparar `dir` e `irm` no CMD e no PowerShell | Tabela e explicação |

### [0.3 Instalando Git, VS Code, Node.js e Python com o winget](../../APOSTILA.md#03-instalando-git-vs-code-nodejs-e-python-com-o-winget)

| Nível | Tarefa | O que entregar |
| --- | --- | --- |
| Básico | Instalar as quatro ferramentas com o winget | Última linha de cada instalação e `git --version` |
| Intermediário | `Get-Command python -All`, `where.exe python`, `py --list` | Qual `python` roda, posição, e se o Anaconda aparece |
| Desafio | `winget list`, `winget upgrade` (só listar) e contar as pastas do PATH | Número de pastas, posições e explicação |

### [0.4 Configurando o VS Code](../../APOSTILA.md#04-configurando-o-vs-code)

| Nível | Tarefa | O que entregar |
| --- | --- | --- |
| Básico | Abrir `econometria` com `code .` e abrir o terminal integrado | O prompt do terminal integrado |
| Intermediário | Instalar as extensões pelo terminal e listar | Lista e extensões companheiras |
| Desafio | Criar `teste-espacos.txt` com espaços e tabulação visíveis | Descrição e contagem de caracteres |

### [0.5 Claude Code no Windows](../../APOSTILA.md#05-claude-code-no-windows)

| Nível | Tarefa | O que entregar |
| --- | --- | --- |
| Básico | `claude --version` e `claude doctor` | Versão e avisos |
| Intermediário | Pedir ao Claude que explique o `CLAUDE.md` do curso e sair | Três regras citadas e forma de saída |
| Desafio | Rodar `criar-pasta-bagunca.ps1` e pedir ao Claude, em modo manual, que organize a pasta | Árvore final, número de permissões, arquivo suspeito |

### [0.6 Checklist final](../../APOSTILA.md#06-checklist-final)

| Nível | Tarefa | O que entregar |
| --- | --- | --- |
| Básico | Rodar os sete comandos de versão à mão | Tabela ferramenta, comando, versão |
| Intermediário | Rodar `verificar-ambiente.ps1` e ver `$LASTEXITCODE` | Resumo, código e explicação |
| Desafio | Simular um PATH vazio e rodar o script | Quantos FALTANDO, se chegou ao resumo e por que fechar a janela desfaz |
