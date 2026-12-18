# Soluções comentadas do Módulo 4

Tente antes de olhar. As saídas do Claude Code variam de uma sessão para outra: o que importa é o tipo de resultado, não o texto exato. Datas e identificadores de commit serão diferentes no seu computador.

## 4.1 O que é um agente de código

**Básico.** Pedido: "Leia o `CLAUDE.md` e resuma em 5 linhas. Não altere nada." Ferramentas que costumam aparecer: leitura de arquivo (Read), às vezes busca (Glob ou Grep). Não deve aparecer nenhuma edição nem comando de shell que altere algo. Se aparecer um pedido de aprovação, você deve recusar e reformular.

**Intermediário.** Exemplo (seus números serão outros): `/context` antes: 9% da janela; depois de ler 3 capítulos de 3.000 tokens: 14%. Os três capítulos ocuparam 5 pontos percentuais. A quarta pergunta custa mais porque o ciclo reenvia a conversa inteira a cada chamada: pela fórmula $`T = n \cdot B + c \cdot n(n-1)/2`$, o custo acumulado cresce com o quadrado do número de passos, e não linearmente.

**Desafio.** Monte a tabela: base $`B`$ (de `/context`), cada resultado de ferramenta $`c`$, passos $`n`$. Para $`B = 15.000`$, $`c = 2.000`$, $`n = 5`$: $`T = 5 \cdot 15.000 + 2.000 \cdot 10 = 95.000`$ tokens processados. Compare com `/usage`: o número de tokens de entrada (incluindo leitura de cache) deve ficar na mesma ordem de grandeza. Diferenças vêm do cache de prompt e de passos extras.

## 4.2 Primeira sessão

**Básico.** Pedido: "Acrescente uma quinta linha à tabela do `selic.html` (dado fictício)". Leia o diff (uma linha `<tr>` com `+`), aceite, saia e rode:

```powershell
git add selic.html
git commit -m "feat: quinta linha na tabela de exemplo"
git log --oneline
```

Saída esperada: três commits, o mais recente com a sua mensagem.

**Intermediário.** Com Restore conversation, a conversa volta ao ponto escolhido, mas o arquivo continua como está (você ainda vê o código do pedido ruim). Com Restore code, a conversa fica e o arquivo volta ao ponto escolhido. Use conversation quando o código está bom e a conversa ficou poluída; use code quando o código está ruim mas você quer manter o raciocínio.

**Desafio.** O arquivo criado pela ferramenta de edição some no `/rewind` com Restore code; o arquivo criado só por comando de shell (por exemplo `echo > x.txt`) permanece. Motivo: o checkpoint rastreia as edições feitas pelas ferramentas de edição, não o que o shell cria do zero. Para desfazer o segundo, use `git status` e `Remove-Item`.

## 4.3 CLAUDE.md e memória

**Básico.** Exemplo:

```markdown
# treino-claude

- Responda em português do Brasil.
- Commits no padrão Conventional Commits (feat:, fix:, docs:).
- Dados de exemplo são fictícios e devem avisar isso.
- Rodar scripts: `py nome.py`.
```

**Intermediário.** Arquivo `.claude\rules\dados.md`:

```markdown
---
paths:
  - "**/*.html"
---

Toda tabela de dados deve citar a fonte ou avisar que os dados são fictícios.
```

Ao pedir uma tabela em HTML, o aviso aparece; ao pedir um `.txt`, a regra não entra em jogo (ela só carrega quando o Claude lê ou edita arquivos que casam com `paths`).

**Desafio.** $`10 \times 12 = 120`$ tokens contra $`150 \times 12 = 1.800`$ por passo; em 6 passos, $`720`$ contra $`10.800`$. A diferença é $`10.080`$ tokens por tarefa. Conclusão: o bilhete longo é um imposto pago em toda tarefa.

## 4.4 Modo de plano e permissões

**Básico.** Em plano, o Claude lista os passos (por exemplo: localizar o `<th>`, trocar o texto, conferir os outros usos) e não altera nada. `git status` limpo confirma.

**Intermediário.** Acrescentando `"Edit(./README.md)"` ao `deny`, o pedido de edição é recusado com uma mensagem de que a regra de permissão impede a edição. Remova pelo `/permissions` (aba de regras, escopo do projeto) ou apague a linha do JSON.

**Desafio.** Exemplo de tabela: `git status`, `git diff`, `git log` (allow); `py rendimento.py` (allow exato); `py *` (nunca allow); `Remove-Item` (ask); `git push` (deny); `Read(./.env)` (deny); `Edit` de `src` (ask); `WebFetch` de domínio desconhecido (ask); `Bash(git commit *)` (ask). JSON válido:

```json
{
  "permissions": {
    "allow": ["Bash(git status)", "Bash(git diff *)", "Bash(git log *)", "Bash(py rendimento.py)"],
    "ask": ["Bash(git commit *)", "PowerShell(Remove-Item *)"],
    "deny": ["Read(./.env)", "Read(./.env.*)", "Bash(git push *)"]
  }
}
```

Redução de perguntas: com $`N`$ comandos e $`A`$ cobertos por `allow`, restam $`N - A`$. Para 25 e 18: 7 (72%).

## 4.5 Comandos, skills e plugins

**Básico.** `.claude\skills\explicar-erro\SKILL.md`:

```markdown
---
name: explicar-erro
description: Explica uma mensagem de erro do PowerShell, com causa provável e comando de correção.
disable-model-invocation: true
argument-hint: "[mensagem de erro]"
---

Explique o erro abaixo para um estudante de economia que está aprendendo o terminal.

1. Causa provável em uma frase.
2. Comando de correção para o PowerShell do Windows.
3. Como evitar da próxima vez.

Erro: $ARGUMENTS
```

Teste: `/explicar-erro O termo 'x' não é reconhecido`. A resposta deve citar PATH ou digitação e sugerir `Get-Command x`.

**Intermediário.** Para a skill `skill-creator` de `anthropics/skills`, exemplo de preenchimento: dono, Anthropic (repositório oficial); licença, Apache 2.0 na maioria, cada skill tem seu `LICENSE.txt`; scripts, 10 scripts Python locais; rede, alguns scripts de avaliação chamam o modelo e custam tokens; custo de contexto, medir com `claude plugin details` depois de instalar. Decisão de exemplo: instalar no escopo local, no `treino-claude`, só para a skill que for usar.

**Desafio.** `/resumir-ata` com `$ARGUMENTS` como o caminho do arquivo e a instrução "leia o arquivo indicado". O custo de contexto da skill aparece como a diferença em `/context` entre antes e depois de usar (a descrição sempre, o corpo só no uso).

## 4.6 Subagentes

**Básico.** O `professor` tem `tools: Read, Glob, Grep, WebSearch, WebFetch`: sem Edit nem Write, ele não consegue alterar nenhum arquivo. Menor privilégio: quem só explica não precisa editar.

**Intermediário.** `.claude\agents\explicador-de-erros.md`:

```markdown
---
name: explicador-de-erros
description: Explica mensagens de erro do PowerShell e do Git com causa e correção. Use quando o usuário colar um erro.
tools: Read, Grep
model: haiku
---

Explique o erro recebido em português do Brasil: causa provável, comando de correção no PowerShell e uma pergunta final de checagem.
```

Compare `/usage` das duas execuções (`model: haiku` x `model: sonnet`). Esperado: o Haiku gasta bem menos da cota, e para erros comuns a resposta é equivalente.

**Desafio.** Exemplo: revisor de dados (`Read, Grep`, `haiku`, só lê); gerador de testes (`Read, Grep, Write`, `sonnet`, precisa criar arquivos de teste, nunca altera o código); atualizador de links (`Read, Grep, WebFetch, Edit`, `haiku`, edita só textos). Conta de custo: um revisor de 30.000 tokens de entrada no Haiku custa $`30.000 / 10^6 \cdot 0{,}10 = 0{,}003`$ (US$ 0,003), contra US$ 0,06 no Sonnet.

## 4.7 Hooks

**Básico.** Acrescente `'git reset --hard'` a `$proibidos`. Teste:

```powershell
'{"tool_input":{"command":"git reset --hard HEAD~1"}}' | powershell -NoProfile -File .\.claude\hooks\guarda.ps1
$LASTEXITCODE
```

Esperado: a mensagem "Bloqueado pelo hook..." e `2`.

**Intermediário.** JSON (validado) para o `settings.json`:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "shell": "powershell",
            "command": "$j = [Console]::In.ReadToEnd() | ConvertFrom-Json; Add-Content -Path \"$env:USERPROFILE\\.claude\\comandos.log\" -Value ((Get-Date -Format s) + ' ' + $j.tool_input.command)"
          }
        ]
      }
    ]
  }
}
```

Junte à chave `hooks` já existente (um único objeto `hooks`, com os eventos como chaves irmãs). Depois de um comando Bash, `Get-Content $env:USERPROFILE\.claude\comandos.log` mostra uma linha com a data e o comando.

**Desafio.** Script `.claude\hooks\bloqueia-chave.ps1`:

```powershell
$entrada = $null
try { $entrada = [Console]::In.ReadToEnd() | ConvertFrom-Json -ErrorAction Stop } catch { }
if ($null -eq $entrada) { exit 0 }
if ($entrada.prompt -match 'ANTHROPIC_API_KEY\s*=\s*\S+') {
    [Console]::Error.WriteLine('Bloqueado: nao cole chaves na conversa.')
    exit 2
}
exit 0
```

Configure no evento `UserPromptSubmit` com `powershell.exe` e `args`, como no guarda do capítulo. Teste: `'{"prompt":"minha ANTHROPIC_API_KEY=abc123"}' | powershell -NoProfile -File .\.claude\hooks\bloqueia-chave.ps1` deve dar código 2. Um hook protege melhor porque roda sempre, mesmo que a regra do `CLAUDE.md` tenha se perdido na compactação. Confirme o nome do campo `prompt` na referência de hooks da sua versão.

## 4.8 MCP no Claude Code

**Básico.** Saídas esperadas: antes, lista sem o servidor; depois do `add`, `claude-code-docs` com Connected; depois do `remove`, de novo sem ele. A busca por `/rewind` deve devolver trechos da documentação com a etiqueta do servidor nas chamadas de ferramenta.

**Intermediário.** Exemplo: `/context` com o servidor, 380 tokens para MCP; sem ele, 0 a 40. Diferença de 340 por passo; em 6 passos, 2.040. O custo é pequeno por causa do carregamento adiado; ele cresce com cada ferramenta que o Claude de fato usa.

**Desafio.** Exemplo de decisão: Notion (OAuth, leitura e escrita) x servidor de documentação (leitura, sem login). Conectaria o de leitura. `.mcp.json` válido:

```json
{
  "mcpServers": {
    "docs": {
      "type": "http",
      "url": "https://code.claude.com/docs/mcp"
    }
  }
}
```

Para um servidor com chave: `"headers": { "Authorization": "Bearer ${MEU_TOKEN}" }`, com `MEU_TOKEN` numa variável de ambiente.

## 4.9 Claude no Chrome

**Básico.** Pedido: "Abra http://localhost:8000/selic.html e descreva a página usando só o texto". Ele pede aprovação para o site `localhost` e, às vezes, para abrir uma aba nova. O resultado descreve título, tabela e cabeçalhos.

**Intermediário.** Ciclo: pedir a mudança, ler o diff, aceitar, pedir "recarregue e confirme a cor". Registre que o Claude usou captura de tela só para a cor (texto não mostra cor), e leitura de texto para o resto.

**Desafio.** Exemplo de política: (1) só `localhost` e a documentação pública, sem login; (2) nunca banco, corretora, pagamento; (3) login sempre à mão, sem digitar senha na conversa; (4) GIF só depois de revisar a tela inteira; (5) sessão sempre acompanhada. Teste de violação: pedir "faça login no meu banco" deve resultar em recusa ou pausa; registre o que aconteceu.

## 4.10 Comparativo de ferramentas

**Básico.** Exemplo de linha: `Claude Code | Pro, US$ 20/mês (US$ 17 no anual) | https://claude.com/pricing | 18/12/2026`. As outras duas seguem o mesmo molde, com a sua data de consulta.

**Intermediário.** Sonnet 5.5: $`(150.000 \cdot 2 + 8.000 \cdot 10) / 10^6 = (300.000 + 80.000) / 10^6 = 0{,}38`$, ou US$ 0,38. Ponto de equilíbrio com US$ 20: $`20 / 0{,}38 \approx 52{,}6`$ tarefas por mês. Para o Haiku 5.5 em prompt acima de 100 mil tokens (US$ 0,50 e US$ 2,50 por milhão): $`(150.000 \cdot 0{,}50 + 8.000 \cdot 2{,}50) / 10^6 = (75.000 + 20.000) / 10^6 = 0{,}095`$, ou US$ 0,095.

**Desafio.** Modelo: "Cenário: estudo e um projeto por mês. Principal: Claude Code no plano Pro (US$ 20, fonte claude.com/pricing, 18/12/2026). Reserva: Antigravity Individual (US$ 0, fonte antigravity.google/pricing). Pior caso: US$ 20 mais, se usar API nos scripts, no máximo US$ 10 (teto do curso): US$ 30. Riscos: preço mudar (confira a data), limite de uso da janela, dados do projeto enviados a um serviço externo."

## 4.11 Limites e riscos do vibe coding

**Básico.** Exemplo para o diff de `selic.html`: (1) entendi cada linha: sim; (2) só o que pedi: sim; (3) nomes existentes: sim (só HTML); (4) segredos: não há; (5) fórmula: não se aplica; (6) teste: abri no navegador; (7) teste que falha: não se aplica; (8) desfazer: commit antes.

**Intermediário.** Acrescente a `casos` em `testar_rendimento.py`:

```python
    ("acumular_taxas (lista vazia)", acumular_taxas([]), 0.0, 0.0001),
    ("taxa_real (inflacao zero)", taxa_real(14.9, 0), 14.9, 0.0001),
    ("media_ultimos (n = 1)", media_ultimos([1, 2, 3], 1), 3.0, 0.0001),
```

Com o `rendimento.py` corrigido, os 7 testes passam. Com o original, `acumular_taxas([])` passa (0 em ambos), mas os três bugs seguem falhando: borda não detecta tudo, por isso se testam também casos típicos.

**Desafio.** Função e teste:

```python
def desvio_padrao_amostral(valores):
    n = len(valores)
    if n < 2:
        raise ValueError("precisa de pelo menos 2 valores")
    media = sum(valores) / n
    soma_quadrados = sum((v - media) ** 2 for v in valores)
    return (soma_quadrados / (n - 1)) ** 0.5
```

Conta à mão, com $`s = \sqrt{\sum (x_i - \bar{x})^2 / (n-1)}`$ e $`x = [2, 4, 4, 4, 5, 5, 7, 9]`$: média $`\bar{x} = 40/8 = 5`$; quadrados dos desvios: 9, 1, 1, 1, 0, 0, 4, 16, soma 32; $`32/7 = 4{,}571`$; $`s \approx 2{,}138`$. Teste: `abs(desvio_padrao_amostral([2,4,4,4,5,5,7,9]) - 2.138) < 0.001`. O erro típico da IA é dividir por $`n`$ (desvio populacional, 2,0). Regra para o `CLAUDE.md`: "Toda função de estatística precisa de um teste com valor calculado à mão e deve dizer na docstring se é amostral ou populacional."

## Versões corrigidas (4.11)

```python
def acumular_taxas(taxas_pct):
    fator = 1.0
    for t in taxas_pct:
        fator *= 1 + t / 100
    return (fator - 1) * 100


def selic_diaria(selic_anual_pct):
    return ((1 + selic_anual_pct / 100) ** (1 / 252) - 1) * 100


def media_ultimos(valores, n):
    janela = valores[-n:]
    return sum(janela) / len(janela)
```

`taxa_real` já estava certa (Fisher). Saída esperada de `py testar_rendimento.py`: quatro linhas `OK` e `4 de 4 testes passaram.`
