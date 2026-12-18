# Exercícios do Módulo 2. Git e GitHub

Cada capítulo tem 3 exercícios: básico, intermediário e desafio. As soluções comentadas estão em [`solucoes.md`](solucoes.md). Tente sozinho antes de abrir.

Onde praticar:

- **Pasta de treino** `$HOME\treino-git\relatorio-ipca`: criada no capítulo 2.3 e usada até o 2.11. Pode errar à vontade.
- **Pasta de conflito** `$HOME\treino-git\conflito`: criada pelo script `criar-conflito.ps1` (capítulo 2.7).
- **Repositório do curso** `$HOME\cursos\curso-ia` e o seu `curso-ia` no GitHub: só quando o exercício pedir.

Como entregar: cole num arquivo `notas\m02-exercicios.md` do seu repositório do curso (ou mostre ao subagente corretor) os comandos que rodou, as saídas e as respostas escritas.

## Arquivos desta pasta

| Arquivo | Para que serve |
| --- | --- |
| `README.md` | Esta lista |
| `solucoes.md` | Soluções comentadas, com comandos e saídas esperadas |
| `criar-conflito.ps1` | Monta em `$HOME\treino-git\conflito` um repositório com um conflito de merge pronto (capítulo 2.7). Não mexe em nada fora dessa pasta |
| `verificar-site.yml` | Workflow de exemplo do GitHub Actions que gera o site e falha se `site/index.html` não for criado (capítulo 2.12) |

Para rodar o script, a partir da pasta do curso:

```powershell
powershell -ExecutionPolicy Bypass -File .\exercicios\m02\criar-conflito.ps1
```

## Lista por capítulo

| Capítulo | Nível | Exercício | O que entregar |
| --- | --- | --- | --- |
| [2.1](../../APOSTILA.md#21-controle-de-versão-o-que-o-git-resolve) | Básico | Git × GitHub em três frases | As três frases |
| 2.1 | Intermediário | Contar os commits do curso | O número e o comando usado |
| 2.1 | Desafio | Espaço das cópias do TCC × Git | A conta e a hipótese |
| [2.2](../../APOSTILA.md#22-configuração-inicial-do-git-e-conta-no-github) | Básico | Conferir o e-mail `noreply` | Saída de `git config --global user.email` e a explicação |
| 2.2 | Intermediário | Ler o `.gitconfig` | Cada linha ligada ao comando que a criou |
| 2.2 | Desafio | CSV de 5.000 linhas, LF × CRLF | Linhas no diff com e sem `autocrlf` e bytes a mais |
| [2.3](../../APOSTILA.md#23-primeiro-repositório-init-add-commit-log-e-diff) | Básico | Commit do IPCA de março | Saída de `git log --oneline` |
| 2.3 | Intermediário | Duas mudanças em dois commits | Saídas de `git show --stat` dos dois commits |
| 2.3 | Desafio | Bits do hash e colisões | As contas |
| [2.4](../../APOSTILA.md#24-gitignore-e-readme-em-markdown) | Básico | Ignorar `notas-pessoais.txt` | Saída de `git check-ignore -v` |
| 2.4 | Intermediário | Tirar `segredo.env` do rastreamento | Comandos, saída do `git log` e a explicação |
| 2.4 | Desafio | README do "Monitor da Selic" | O arquivo `README.md` |
| [2.5](../../APOSTILA.md#25-repositório-remoto-push-clone-pull-e-fetch) | Básico | Ler `git remote -v` e `git status` | Explicação de cada linha |
| 2.5 | Intermediário | `fetch` e `git log main..origin/main` | Saídas e o que o comando mostra |
| 2.5 | Desafio | Provocar e resolver divergência | Contagem ahead/behind e o `git log --graph` |
| [2.6](../../APOSTILA.md#26-branches-e-merge) | Básico | Branch `inclui-junho` | Tipo de merge e saídas |
| 2.6 | Intermediário | Duas branches, dois merges | `git log --oneline --graph` e qual foi fast-forward |
| 2.6 | Desafio | Recriar branch apagada pelo reflog | Comandos e a lição |
| [2.7](../../APOSTILA.md#27-conflitos-de-merge) | Básico | Resolver com Accept Incoming | Conteúdo final e `git log --graph` |
| 2.7 | Intermediário | Conflito no título, merge editor | Descrição dos painéis |
| 2.7 | Desafio | Conflito modify/delete | Tipo de conflito e as duas resoluções |
| [2.8](../../APOSTILA.md#28-boas-mensagens-de-commit) | Básico | Reescrever 4 mensagens | As 4 mensagens novas |
| 2.8 | Intermediário | Duas mudanças, dois commits, um com corpo | `git log -2` |
| 2.8 | Desafio | Investigar o histórico do curso | Capítulo com mais commits e o primeiro do módulo 1 |
| [2.9](../../APOSTILA.md#29-pull-requests-issues-e-revisão-de-código) | Básico | Issue com lista e código | Link da issue |
| 2.9 | Intermediário | PR com Squash and merge | Link do PR, contagem de commits e o porquê do aviso |
| 2.9 | Desafio | Revisão com pedido de mudança | Link do PR e `git log --graph` |
| [2.10](../../APOSTILA.md#210-desfazer-coisas-com-segurança) | Básico | Comando seguro para 4 situações | As 4 respostas |
| 2.10 | Intermediário | Juntar 3 commits com `reset --soft` | `git log` antes e depois |
| 2.10 | Desafio | Recuperar tudo pelo reflog | Comandos e cada `HEAD@{n}` explicado |
| [2.11](../../APOSTILA.md#211-rebase-tags-e-releases) | Básico | Próximas versões SemVer | As 4 versões |
| 2.11 | Intermediário | Rebase × merge, contando commits | As contagens |
| 2.11 | Desafio | Conflito no rebase e tag `v0.2` | Comandos e a mensagem da tag |
| [2.12](../../APOSTILA.md#212-github-actions-automação-e-integração-contínua) | Básico | Ler o `pages.yml` | As 3 respostas |
| 2.12 | Intermediário | Fazer a verificação falhar e corrigir | Linha do erro no log e link do PR |
| 2.12 | Desafio | Minutos no Windows × Linux e versão do Python | Contas e trecho do log |
| [2.13](../../APOSTILA.md#213-github-pages-o-curso-no-ar-e-o-começo-do-portfólio) | Básico | Os três endereços | Os três links funcionando |
| 2.13 | Intermediário | Mudança via PR e cronômetro do deploy | Link do PR e o tempo medido |
| 2.13 | Desafio | README de perfil completo | Link do perfil e a lista do que falta |
