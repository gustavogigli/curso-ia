# Exercícios do Módulo 1. Terminal

Todos os exercícios são tarefas no PowerShell (Windows PowerShell 5.1 ou PowerShell 7). A maior parte usa a pasta de treino `~\treino-terminal`, criada pelo script desta pasta.

## Arquivos desta pasta

| Arquivo | Para que serve |
| --- | --- |
| `criar-bagunca.ps1` | Cria `C:\Users\<usuário>\treino-terminal` com arquivos de exemplo (CSV da Selic do Copom, IPCA do IBGE, "PDFs" falsos de atas, notas de aula, um log de 1.200 linhas). Só escreve dentro dessa pasta. Se ela já existir, avisa e não mexe em nada. Com `-Recriar`, apaga e recria a pasta, mas só se ela tiver sido criada pelo próprio script. |
| `solucoes.md` | Soluções comentadas, com os comandos e a saída esperada. Tente antes de olhar. |

## Como criar (ou recriar) a pasta de treino

Na pasta do curso (`~\cursos\curso-ia`):

```powershell
powershell -ExecutionPolicy Bypass -File .\exercicios\m01\criar-bagunca.ps1
```

Depois do capítulo 1.6 (política de execução configurada), basta:

```powershell
.\exercicios\m01\criar-bagunca.ps1
.\exercicios\m01\criar-bagunca.ps1 -Recriar
```

A segunda linha apaga a pasta de treino e cria de novo, do zero.

## Lista de exercícios

O que entregar: os comandos que você usou (copie do terminal ou do `Get-History`) e, quando o exercício pedir, a resposta em uma ou duas frases. Guarde num arquivo `~\treino-terminal\respostas-m01.txt` se quiser revisar depois.

| Capítulo | Nível | Exercício | O que entregar |
| --- | --- | --- | --- |
| [1.1 Anatomia de um comando](../../APOSTILA.md#11-anatomia-de-um-comando) | Básico | Identificar comando, parâmetros e switches em três comandos | As três classificações |
| 1.1 | Intermediário | Achar os cmdlets de `Location` e os cmdlets por trás de `pwd` e `cat` | Os comandos e os nomes encontrados |
| 1.1 | Desafio | Reescrever `ls ~\Documents *.docx -Recurse` na forma completa | O comando completo e a confirmação de que dá o mesmo resultado |
| [1.2 Navegar entre pastas](../../APOSTILA.md#12-navegar-entre-pastas) | Básico | Chegar em `quizzes` só com Tab e voltar para a home | Os comandos |
| 1.2 | Intermediário | Ir de `site` para `Documents` por caminho relativo e absoluto | Os dois comandos e o número de `..` |
| 1.2 | Desafio | Descobrir se Documentos está no OneDrive, sem o Explorador | Os comandos e a conclusão |
| [1.3 Criar, copiar, mover, renomear e apagar](../../APOSTILA.md#13-criar-copiar-mover-renomear-e-apagar) | Básico | Criar `trabalhos`, mover os `.docx` e apagar a v1 | Os comandos e o `ls` final |
| 1.3 | Intermediário | Criar `brutos` e `tratados`, mover, copiar com outro nome e apagar o backup | Os comandos e a saída de `ls dados -Recurse` |
| 1.3 | Desafio | Criar `indice.txt` com acentos e renomear o arquivo com espaços usando Tab | Os comandos e o conteúdo do arquivo |
| [1.4 Ler arquivos](../../APOSTILA.md#14-ler-arquivos) | Básico | Cabeçalho, 3 últimas linhas e total de linhas do IPCA | Os comandos e os números |
| 1.4 | Intermediário | Achar as linhas dos 2 primeiros erros do log | O comando e os números das linhas |
| 1.4 | Desafio | Contar reuniões do Copom de 2024 com `Select-String` e explicar o risco do padrão | O comando, o número e a explicação |
| [1.5 Variáveis de ambiente e PATH](../../APOSTILA.md#15-variáveis-de-ambiente-e-path) | Básico | Posição do Git no PATH | O comando e a posição |
| 1.5 | Intermediário | Classificar `ls`, `mkdir`, `Get-Date`, `node` e `claude` com `Get-Command` | A tabela com o tipo de cada um |
| 1.5 | Desafio | Variável `SELIC_META` numa frase e por que outra janela não a vê | Os comandos e a explicação |
| [1.6 Política de execução de scripts](../../APOSTILA.md#16-política-de-execução-de-scripts) | Básico | Ler `Get-ExecutionPolicy -List` | A política efetiva e o escopo |
| 1.6 | Intermediário | Testar o escopo `Process` com `Restricted` | O que aconteceu nas duas janelas e por quê |
| 1.6 | Desafio | Criar e rodar `ola.ps1`; e se viesse por e-mail? | Os comandos e a explicação |
| [1.7 Lendo mensagens de erro](../../APOSTILA.md#17-lendo-mensagens-de-erro) | Básico | Identificar as partes do erro de `cd` para pasta inexistente | Cmdlet, categoria e `FullyQualifiedErrorId` |
| 1.7 | Intermediário | Provocar 3 erros e recuperar o primeiro com `$Error` | Os comandos e a mensagem recuperada |
| 1.7 | Desafio | Escrever o pedido de ajuda para o erro de pasta existente e resolver de duas formas | O pedido e as duas soluções |
| [1.8 Atalhos e produtividade](../../APOSTILA.md#18-atalhos-e-produtividade) | Básico | Achar com Ctrl+R o comando que contava erros | O comando e o `Id` no `Get-History` |
| 1.8 | Intermediário | Ordenar `aulas` por data com pipes | O comando |
| 1.8 | Desafio | Função `selic` no perfil | O trecho do perfil e o resultado |
