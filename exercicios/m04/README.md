# Exercícios do Módulo 4. Programar com IA

Os exercícios usam o Claude Code pelo seu plano (sem API, sem custo extra) e a pasta de treino `C:\Users\gusta\cursos\treino-claude`. Ninguém aqui apaga nada fora dessa pasta.

## Arquivos desta pasta

| Arquivo | Para que serve |
| --- | --- |
| `criar-projeto-treino.ps1` | Cria `C:\Users\<usuário>\cursos\treino-claude`, inicia o Git, copia `rendimento.py` e faz o primeiro commit. Só escreve dentro dessa pasta. Se ela já existir, avisa e não mexe em nada. Com `-Recriar`, apaga e recria, mas só se a pasta tiver sido criada pelo próprio script. |
| `rendimento.py` | Funções de rendimento "escritas por uma IA" com bugs plantados, para o 4.11. Não corrija antes de chegar lá. |
| `testar_rendimento.py` | Testes com valores calculados à mão, para o 4.11. Copie para a pasta de treino só no passo 5 do capítulo. |
| `solucoes.md` | Soluções comentadas. Tente antes de olhar. |

## Como criar (ou recriar) a pasta de treino

Na pasta do curso (`C:\Users\gusta\cursos\curso-ia`):

```powershell
powershell -ExecutionPolicy Bypass -File .\exercicios\m04\criar-projeto-treino.ps1
powershell -ExecutionPolicy Bypass -File .\exercicios\m04\criar-projeto-treino.ps1 -Recriar
```

A segunda linha apaga a pasta de treino e cria de novo, do zero.

## Lista de exercícios

O que entregar: o que o exercício pedir (comandos, trechos de arquivo, uma ou duas frases). Guarde em `~\cursos\treino-claude\respostas-m04.md` se quiser revisar depois.

| Capítulo | Nível | Exercício | O que entregar |
| --- | --- | --- | --- |
| [4.1 O que é um agente de código](../../APOSTILA.md#41-o-que-é-um-agente-de-código-e-como-o-claude-code-trabalha-por-dentro) | Básico | Resumo do CLAUDE.md do repositório sem alterar nada; listar as ferramentas usadas | A lista de ferramentas |
| 4.1 | Intermediário | `/context` antes e depois de ler 3 capítulos; explicar por que a 4ª pergunta custa mais | Os dois percentuais e a explicação |
| 4.1 | Desafio | Tabela do exemplo numérico com seus números e comparação com `/usage` | A tabela e a conclusão |
| [4.2 Primeira sessão](../../APOSTILA.md#42-primeira-sessão-pedir-ler-o-diff-aceitar-desfazer-com-checkpoints-e-git) | Básico | Ciclo completo com uma quinta linha na tabela e commit `feat:` | O `git log --oneline` |
| 4.2 | Intermediário | Diferença entre Restore conversation e Restore code | Uma descrição |
| 4.2 | Desafio | Arquivo por shell x arquivo por edição no `/rewind` | Qual sumiu e por quê |
| [4.3 CLAUDE.md e memória](../../APOSTILA.md#43-claudemd-e-a-memória-do-projeto) | Básico | CLAUDE.md de até 15 linhas | O arquivo |
| 4.3 | Intermediário | Regra com `paths:` em `.claude\rules\dados.md` | O arquivo e o teste com `.html` e `.txt` |
| 4.3 | Desafio | Custo do bilhete: 10 x 150 linhas | A diferença em tokens |
| [4.4 Modo de plano e permissões](../../APOSTILA.md#44-modo-de-plano-e-permissões) | Básico | Plano para renomear uma coluna, sem aprovar | Duas frases |
| 4.4 | Intermediário | Regra `deny` para `Edit(./README.md)` | A mensagem de recusa |
| 4.4 | Desafio | Tabela de risco de 10 comandos e JSON válido | A tabela e o JSON |
| [4.5 Comandos, skills e plugins](../../APOSTILA.md#45-comandos-skills-e-plugins) | Básico | Skill `/explicar-erro` | O `SKILL.md` |
| 4.5 | Intermediário | Checklist de uma skill de terceiros (leitura) | A tabela preenchida |
| 4.5 | Desafio | Skill `/resumir-ata` | O `SKILL.md` e a medição de `/context` |
| [4.6 Subagentes](../../APOSTILA.md#46-subagentes) | Básico | Chamar o `professor`; por que ele não edita | Duas frases |
| 4.6 | Intermediário | Subagente `explicador-de-erros` em Haiku vs Sonnet | O arquivo e a comparação |
| 4.6 | Desafio | Tabela de menor privilégio de 3 subagentes | A tabela com contas |
| [4.7 Hooks](../../APOSTILA.md#47-hooks) | Básico | `git reset --hard` na lista do guarda | O código de saída |
| 4.7 | Intermediário | Hook `PostToolUse` que registra comandos | O JSON validado |
| 4.7 | Desafio | Hook `UserPromptSubmit` contra chave colada | O script e o teste |
| [4.8 MCP no Claude Code](../../APOSTILA.md#48-mcp-dentro-do-claude-code-conectar-servidores-prontos) | Básico | Adicionar, usar e remover `claude-code-docs` | As saídas de `claude mcp list` |
| 4.8 | Intermediário | `/context` com e sem o servidor | A diferença de tokens |
| 4.8 | Desafio | Checklist de dois servidores e um `.mcp.json` | A tabela e o JSON |
| [4.9 Claude no Chrome](../../APOSTILA.md#49-claude-no-chrome-para-automatizar-o-navegador) | Básico | Descrever `selic.html` só com leitura de texto | O que ele pediu para aprovar |
| 4.9 | Intermediário | Mudar o cabeçalho e conferir no navegador | O ciclo registrado |
| 4.9 | Desafio | Política de uso com 5 regras e testes | A política e os resultados |
| [4.10 Comparativo de ferramentas](../../APOSTILA.md#410-cursor-github-copilot-codex-e-outras-ferramentas-tabela-comparativa) | Básico | Tabela de 3 ferramentas com fonte e data | A tabela |
| 4.10 | Intermediário | Custo de 150.000 + 8.000 tokens e ponto de equilíbrio | A conta |
| 4.10 | Desafio | Recomendação de uma página | O texto |
| [4.11 Limites e riscos do vibe coding](../../APOSTILA.md#411-limites-e-riscos-do-vibe-coding-como-revisar-código-que-você-não-escreveu) | Básico | Checklist de 8 passos no diff do `selic.html` | Uma linha por passo |
| 4.11 | Intermediário | Casos de borda no `testar_rendimento.py` | O arquivo e o resultado |
| 4.11 | Desafio | `desvio_padrao_amostral` revisada com método | A função, o teste e a regra do CLAUDE.md |
