# O que conferir no Windows

Os módulos 3 a 14 foram escritos e testados num computador Linux, sem chave de API e sem acesso a alguns sites. Todo código que não precisa de chave nem de internet rodou de verdade (Python 3.14, com as versões de biblioteca citadas nos capítulos). Esta lista junta o que ainda precisa ser conferido no seu Windows. Quando você chegar ao capítulo, rode o item, compare com o esperado e, se algo diferir, peça ao subagente `atualizador` para propor a correção num branch.

## Já conferido em 18/12/2026

- Formato da API de atas do Copom (`www.bcb.gov.br/api/servico/sitebcb/copom/atas` e `atas_detalhes`): chaves `conteudo`, `nroReuniao`, `dataPublicacao`, `titulo`, `urlPdfAta` e `textoAta` (HTML com seções A a D e parágrafos numerados), como o capítulo 8.11 usa.
- Formato da API de agregados do IBGE (tabela 1737, variável 63): lista com `resultados`, `series` e `serie` com chaves `AAAAMM`, como o capítulo 10.13 usa.
- Formato da API do SGS do Banco Central (`data` em `dd/mm/aaaa`, `valor` como texto), usado nos capítulos 7.3, 7.10 e 10.13.

## Os pontos mais importantes

1. **Chamadas reais à API** (módulos 6 a 9, 13 e 14): os números de tokens e de custo dos exemplos são estimativas com a conta mostrada. Rode com a sua chave e compare; o custo de cada um é de frações de centavo.
2. **Telas que mudam com frequência**: Console da Anthropic (6.2), Claude.ai (3.10, 5.x), menus do Claude Code (`/context`, `/effort`, `/usage`, `/rewind`, `/agents`, `/mcp`), Colab (12.12, 13.3), LM Studio e Ollama (13.4), Streamlit Community Cloud (9.8).
3. **`npx` como comando de servidor MCP no Windows** (4.8, 7.9): se o Claude Code não iniciar o servidor, tente com `cmd /c npx ...`.
4. **Permissões com `Bash(...)` ou `PowerShell(...)`** (4.4, 4.7): confira qual ferramenta de shell o seu Claude Code usa no Windows.
5. **Instalação de pacotes no Python 3.14 do Windows**: `chromadb` (8.5), `sentence-transformers` e `torch` (8.3, 12.x), `xgboost` e `lightgbm` (11.10, com rodas para 3.14 já publicadas), `crewai` (7.13, que pede Python 3.13).
6. **Base real de crédito** (11.13): o capítulo foi escrito com uma base sintética no mesmo formato; com a base da UCI os números mudam, e a conclusão pode mudar.
7. **Acentos no PowerShell 5.1**: se aparecerem caracteres estranhos, `chcp 65001` ou `$env:PYTHONUTF8 = "1"` resolvem a exibição.

## Lista completa, por módulo


### Testes no Windows: módulo 3

Rodar no Windows 11, PowerShell 5.1 e PowerShell 7, a partir de `C:\Users\gusta\cursos\curso-ia\exercicios\m03`. Os scripts `.ps1` foram escritos só com caracteres ASCII, de propósito. Nada foi executado no Linux (o PowerShell não existe aqui); a saída esperada foi calculada com Python e conferida contra as contas do texto.

1. `Get-ChildItem texto-*.txt` (3.2). Esperado: dois arquivos, `texto-en.txt` com 245 bytes e `texto-pt.txt` com 250 bytes (UTF-8 sem BOM). Conferir os tamanhos e o cabeçalho "Diretório:" em português.
2. `$texto = (Get-Content .\texto-pt.txt -Raw -Encoding UTF8).Trim()` seguido de `($texto -split '\s+' | Where-Object { $_ }).Count` (3.2). Esperado: `41`.
3. `$texto.Length` (3.2). Esperado: `241`. Conferir se os acentos foram lidos certo (se vier 250, a leitura foi em bytes ou com codificação errada).
4. `.\estimar-tokens.ps1 -Arquivo .\texto-pt.txt -Idioma pt` (3.2). Esperado: `Palavras: 41`, `Caracteres: 241`, `Tokens estimados (pt, fator 1.47): 60`. Conferir se o fator aparece como `1.47` ou `1,47` conforme a cultura.
5. `.\estimar-tokens.ps1 -Arquivo .\texto-en.txt -Idioma en` (3.2). Esperado: `Palavras: 39`, `Caracteres: 245`, `Tokens estimados (en, fator 1.1): 43` (ou `1,1`).
6. No Claude Code (plano com Claude Code): `claude`, depois `/context`, enviar `Responda só "ok": ` com o texto em português, `/context` de novo (3.2 e 3.3). Conferir se o comando `/context` existe e mostra o total de tokens de mensagens; anotar a diferença. Conferir o rótulo da categoria de mensagens na versão instalada.
7. `/compact` e `/clear` no Claude Code (3.3). Conferir que `/context` cai depois de `/compact`.
8. `/effort status`, `/effort low`, `/effort high` e `/usage` no Claude Code (3.7). Conferir a mensagem exata de cada um e se `/effort` aceita os níveis na versão instalada.
9. `.\calculadora-custo.ps1 -Modelo haiku -Entrada 8000 -Saida 600 -Requisicoes 100` (3.8). Esperado, linha a linha:
   - `Modelo: haiku`
   - `Tokens de entrada por requisicao: 8000 (US$ 0.1 por milhao)` (o `$` antes de `0.1` não deve sumir; no PowerShell, `US$ $precoEntrada` expande só a variável, mas conferir)
   - `Tokens de saida por requisicao: 600 (US$ 0.5 por milhao)`
   - `Requisicoes: 100   Batch: False`
   - `Custo por requisicao (US$): 0.001100`
   - `Custo total (US$): 0.110000`
10. Mesmo comando com `-Batch` (3.8). Esperado: `Custo total (US$): 0.055000`.
11. `.\calculadora-custo.ps1 -Modelo sonnet -Entrada 8000 -Saida 600 -Requisicoes 100` (3.8). Esperado: `Custo total (US$): 2.200000`.
12. `.\calculadora-custo.ps1 -Modelo haiku -Entrada 150000 -Saida 1000` (3.8). Esperado: `Custo total (US$): 0.077500`.
13. `.\calculadora-custo.ps1 -Modelo haiku -Entrada 75000 -Saida 500 -Requisicoes 2` (3.8). Esperado: `Custo total (US$): 0.015500`.
14. `.\calculadora-custo.ps1 -Modelo gpt` (3.8, erro intencional, opcional). Esperado: erro de validação do parâmetro `Modelo` listando os valores permitidos; conferir a frase em português do sistema.
15. `calculadora-m03.xlsx` no Excel em português do Brasil (3.3, 3.4, 3.5, 3.7, 3.8). Conferir: aba `softmax` com E1 = 1 dá 0,6439; 0,2369; 0,0871; 0,0321; aba `preferencia` dá 0,69 e 0,371; aba `contexto` com K1 = 10 dá 38000 e 0,0038; aba `custo` com os valores iniciais dá 0,0011 por requisição, 0,11 no total, comparação 0,0011; 0,022; 0,044; 0,088, e cache 0,1 contra 0,0123. As fórmulas foram gravadas em inglês (IF, INDEX, MATCH, SUM, SUMIF, EXP, LN) e o Excel as exibe em português; conferir se `SUMIF` aparece como `SOMASE` e se nenhum `#NOME?` aparece. Os valores foram recalculados no LibreOffice (Linux) e batem com as contas do capítulo.
16. Claude.ai (3.10): conferir os nomes dos botões na sua tela (Projects, + New Project, Set project instructions, Save instructions, Add files or photos, Export, Settings > Capabilities > Create and edit files) e se o app está em português ou inglês. A central de ajuda foi lida em 18/12/2026; a tela pode ter mudado.
17. Claude.ai (3.7): o seletor de modelo e de esforço ao lado do botão de enviar (nomes dos níveis: Low, Medium, High, Extra high, Max, e a chave Thinking) conforme o seu plano.
18. Claude.ai (3.5, 3.9): a busca na web pode estar disponível ou não no seu plano; anotar o nome do controle na sua tela.

### Testes no Windows: Módulo 4

Conferir no Windows 11 (PowerShell 5.1 e PowerShell 7), com o Claude Code 2.1.351 ou mais novo (winget). As saídas do Claude Code mudam toda semana: confira o tipo de resultado, não o texto exato. Itens marcados com (CONFERIR FRASE) trazem texto que veio da documentação em inglês ou do sistema.

#### Preparação

1. `cd C:\Users\gusta\cursos\curso-ia` seguido de `powershell -ExecutionPolicy Bypass -File .\exercicios\m04\criar-projeto-treino.ps1`. Esperado: `Pasta criada em C:\Users\gusta\cursos\treino-claude` e uma linha `<hash> chore: pasta de treino do modulo 4`. Conferir que o script funciona no 5.1 e no 7, que `git init -b main` aceita (Git 2.28 ou mais novo) e que `rendimento.py` foi copiado. Rodar de novo: esperado `A pasta ... ja existe. Nada foi alterado.`
2. Rodar com `-Recriar`: a pasta é apagada e recriada (só porque o arquivo `.criado-pelo-curso` existe).

#### 4.1

3. `claude --version`. Esperado: `2.1.351 (Claude Code)` ou mais novo.
4. `claude` na pasta do curso, depois `/context`, `/usage`. Esperado: grade de contexto e uso. Conferir se `/usage` mostra o aviso sobre custo estimado em plano Pro. (CONFERIR FRASE)
5. Interromper com `Esc` durante uma busca: a chamada é cancelada.

#### 4.2

6. Modo no rodapé e o ciclo do `Shift+Tab`: confirmar quais nomes aparecem (manual, accept edits, plan, auto) e qual é o modo inicial na sua conta. (CONFERIR FRASE)
7. Pedido de `selic.html`: a caixa de aprovação mostra o diff e as opções "Yes" e "No"? Conferir os textos exatos das opções.
8. `/diff` lista `selic.html`.
9. `git add selic.html`; `git commit -m "feat: pagina de exemplo da Selic"`; `git log --oneline` mostra 2 commits.
10. `/rewind` e `Esc` duas vezes: abrem o menu com "Restore code and conversation", "Restore conversation", "Restore code", "Never mind". (CONFERIR FRASE)
11. Arquivo criado por comando de shell (`lixo.txt`) permanece após Restore code; `git status --short` mostra `?? lixo.txt`; `Remove-Item .\lixo.txt` o remove.

#### 4.3

12. `/init` cria `CLAUDE.md` na pasta. `/memory` lista os arquivos. `/context` mostra a linha de memória.
13. `Set-Content -Path CLAUDE.local.md -Value "..." -Encoding UTF8`, `git check-ignore -v CLAUDE.local.md` (sem saída antes do `Add-Content`), e depois `.gitignore:3:CLAUDE.local.md	CLAUDE.local.md` (a linha pode variar).
14. Importação `@C:/Users/gusta/...` com barras normais carrega o arquivo; com barras invertidas não.

#### 4.4

15. `/plan <descrição>`: muda para plano e propõe passos, sem editar. `Ctrl+G` abre o plano no editor padrão no Windows (conferir qual editor abre).
16. `.claude\settings.json` do capítulo carrega: `/permissions` lista as regras; `/status` mostra `Project settings` em `Setting sources`. (CONFERIR FRASE)
17. `deny` em `Read(./.env)` realmente bloqueia a leitura. Conferir se o nome da ferramenta no Windows é `Bash` (Git Bash) ou `PowerShell` e se as regras `Bash(git ...)` funcionam com a ferramenta ativa; se a ferramenta for PowerShell, reescrever as regras como `PowerShell(...)`.

#### 4.5

18. Skill `/revisar-diff` aparece no menu `/` e em `/skills`; o `argument-hint` entre aspas aparece como `[foco da revisão]`.
19. `/plugin marketplace add anthropics/skills`: confirma que adiciona. Conferir o nome do marketplace e dos pacotes na aba Discover (a nota do curso cita `document-skills` e `example-skills`). Não instalar sem decisão do aluno.
20. `claude plugin list` e `claude plugin details <nome>` funcionam no 2.1.351.

#### 4.6

21. `Get-ChildItem .claude\agents` na pasta do curso lista os 3 arquivos (os tamanhos do texto são ilustrativos).
22. `Get-Content .claude\agents\corretor.md -TotalCount 6` imprime as 6 primeiras linhas conforme o capítulo.
23. `@agent-professor ...` chama o subagente; `/tasks` mostra a tarefa. Conferir se a chamada por `@agent-nome` funciona e como aparece no autocompletar.
24. Subagente `revisor-html` sem `Edit` recusa editar.

#### 4.7

25. `guarda.ps1` com JSON de teste via `powershell -NoProfile -File`: `git push --force` retorna `2` e imprime a mensagem; `git status` retorna `0`. Conferir como o PowerShell 5.1 mostra o stderr (pode vir como erro vermelho com prefixo).
26. `Get-Content .claude\settings.json -Raw | ConvertFrom-Json | Out-Null; if ($?) { 'JSON valido' }` imprime `JSON valido`.
27. `/hooks` lista `PreToolUse` e `Notification`. Conferir se o hook com `command: "powershell.exe"` e `args` funciona com `${CLAUDE_PROJECT_DIR}` (barras normais no caminho) e se `"onFailure": "block"` é aceito no campo.
28. Bloqueio real: pedir `git push --force origin main` mostra a mensagem do hook e, ao mesmo tempo, a regra `deny` do 4.4 cobre.
29. `[System.Media.SystemSounds]::Asterisk.Play()` toca no PowerShell 5.1 e no 7, rodando como hook `Notification` com `"shell": "powershell"`.
30. `Measure-Command { ... }` retorna uma coluna `TotalMilliseconds`. Registrar o valor.
31. Exercício 4.7 (desafio): confirmar que o JSON de `UserPromptSubmit` traz o campo `prompt` e que o código 2 bloqueia a mensagem.

#### 4.8

32. `claude mcp add --transport http claude-code-docs https://code.claude.com/docs/mcp` imprime `Added HTTP MCP server claude-code-docs with URL: https://code.claude.com/docs/mcp to local config` e `File modified:`. (CONFERIR FRASE)
33. `claude mcp list` mostra `claude-code-docs` conectado. Conferir os símbolos no Windows Terminal.
34. `node --version` imprime `v24.x` ou a LTS instalada (o capítulo usa `v24.12.0` como exemplo).
35. `claude mcp add playwright -- npx -y @playwright/mcp@latest` funciona no Windows nativo (sem `cmd /c`), conecta e abre o navegador. Se falhar, registrar o erro e a correção (por exemplo, `cmd /c npx`).
36. `claude mcp remove claude-code-docs` imprime `Removed MCP server "claude-code-docs" from local config`. (CONFERIR FRASE)

#### 4.9

37. `claude --chrome` e `/chrome` mostram o status da extensão. Conferir o texto "Not connected" e a opção "Reconnect extension". (CONFERIR FRASE)
38. `py -m http.server 8000` imprime `Serving HTTP on :: port 8000 (http://[::]:8000/) ...` (pode ser `0.0.0.0` conforme a versão do Python 3.14). (CONFERIR FRASE)
39. A caixa de permissão "Claude in Chrome wants to ..." aparece para `localhost`.
40. Verificar a estimativa de 1.365 tokens por captura de 1280 x 800 (fórmula largura x altura / 750) na documentação de visão da Anthropic.

#### 4.10

41. O bloco de PowerShell do 4.10: `0.17` e `117.647058823529` (as casas decimais finais podem variar entre o 5.1 e o 7).
42. `Set-Content ... "`n"` e a `` `$ `` do capítulo geram o `comparativo.md` com `US$/mes` correto.
43. Reabrir todas as fontes de preço do capítulo na data do teste e atualizar a tabela se mudou (Cursor redirecionava para grok.com em 18/12/2026).

#### 4.11

44. `if (-not (Test-Path rendimento.py)) { Copy-Item ... }` e `git status --short`.
45. `py rendimento.py` imprime `Acumulado: 2.49`, `Real: 9.95`, `Diaria: 0.0591`, `Media: 1.2`.
46. `py testar_rendimento.py` com o arquivo original: três `FALHOU` e `1 de 4 testes passaram.`; com a versão corrigida: `4 de 4 testes passaram.` (validado no Linux com Python 3.14; a mesma saída é esperada no Windows).
47. Codificação: `rendimento.py` e `testar_rendimento.py` são ASCII puro (sem acentos), então rodam sem ajuste de console.

### Testes no Windows: módulo 5

Todos os comandos abaixo são do PowerShell 5.1 e do PowerShell 7. Os módulos de prompt são usados no chat; os únicos comandos de terminal estão nos capítulos 5.8, 5.9 e 5.10.

1. Capítulo 5.8, passo 4. Comando:

   ```powershell
   cd $HOME\cursos\curso-ia
   mkdir exercicios\m05\contexto-teste
   cd exercicios\m05\contexto-teste
   claude
   ```

   Conferir: o `mkdir` mostra "Directory: C:\Users\gusta\cursos\curso-ia\exercicios\m05" com a linha `d----- ... contexto-teste` (a frase "Directory" é em inglês em PS 5.1 e PS 7; confira o formato e o cabeçalho). Conferir também: `claude` abre sem pedir chave; se perguntar sobre `ANTHROPIC_API_KEY`, responder não. Conferir que `/clear` e `/compact` existem na versão instalada (`/help`).
2. Capítulo 5.9, passo 1:

   ```powershell
   cd $HOME\cursos\curso-ia\exercicios\m05
   Copy-Item casos-teste-modelo.csv casos-teste.csv
   notepad casos-teste.csv
   ```

   Conferir: o Bloco de Notas abre com acentos corretos. O CSV está em UTF-8 sem BOM; se os acentos aparecerem quebrados no Bloco de Notas ou no Excel (Excel em pt-BR espera `;` como separador e às vezes BOM), anotar e avisar. Conferir se o Excel abre o CSV em colunas; se não, usar "Dados > De Texto/CSV".
3. Capítulo 5.9, final:

   ```powershell
   git add .
   git commit -m "docs(m05): casos de teste do classificador de tom"
   ```

   Conferir a linha `[main abc1234] ...` e "files changed". Se o branch tiver outro nome, a saída muda.
4. Capítulo 5.10, passo 1:

   ```powershell
   cd $HOME\cursos\curso-ia\exercicios\m05\biblioteca
   dir
   code .
   ```

   Conferir a lista dos 5 arquivos (tamanhos podem diferir) e que o VS Code abre a pasta.
5. Conferir no Claude.ai (plano atual) os nomes de menus citados: "Projetos", "Instruções do projeto", clipe de anexo, seletor de modelo e opção de raciocínio estendido. Os nomes mudam; ajustar o texto dos capítulos 5.1, 5.2 e 5.5 se divergirem.
6. Conferir que o Claude.ai lê os PDFs das atas 282 e 283 e do Focus de 11/12/2026 (links em `links.md`) e que o Ctrl+F do leitor de PDF acha citações literais.
7. Conferir a fórmula do Excel em português `=SE(D2=C2;1;0)` do capítulo 5.9.

### Testes no Windows: módulo 6

Antes de tudo: PowerShell 5.1 e 7, Windows 11, usuário `gusta`, Python 3.14 instalado com winget. Os capítulos 6.1 a 6.3 e 6.11 (modo `--offline` e testes) rodam **sem chave**. Todo o resto exige a chave `ANTHROPIC_API_KEY` (6.2) e gasta frações de centavo. O Linux onde o módulo foi escrito testou os scripts Python contra um servidor falso local (formato de resposta da documentação), com Python 3.14.6 e `anthropic` 2.22.0; nunca com chave real nem com a API paga.

#### Sem chave

1. 6.1: `Invoke-RestMethod "https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados/ultimos/3?formato=json"` deve mostrar tabela com colunas `data` e `valor` (3 linhas). Conferir a formatação exata da tabela.
2. 6.1: `$r = Invoke-WebRequest "<mesma URL>" -UseBasicParsing; $r.StatusCode; $r.Headers["Content-Type"]; $r.Content` deve mostrar `200`, `application/json` (talvez com `; charset=...` no final) e o JSON cru. No PowerShell 5.1, conferir se `-UseBasicParsing` é mesmo necessário e se o erro "Internet Explorer engine is not available" aparece sem ele.
3. 6.1: o laço do IPCA acumulado (`foreach` com `[double]$item.valor`) deve imprimir `IPCA acumulado em 3 meses: 2,33%` com os valores 0.82, 0.14, 0.36 (com vírgula decimal no Windows em português; conferir se `{0:N2}` usa a cultura do sistema nos dois PowerShell).
4. 6.1: `Invoke-RestMethod` na série `99999999` deve dar erro com status HTTP (404 ou 400). Conferir qual aparece e a frase exata em português.
5. 6.3: sequência da pasta de treino: `mkdir ~\cursos\teste-segredo`, `git init`, `Set-Content -Path .env -Value "..." -Encoding ascii`, `git status --short` mostra `?? .env`; depois `.gitignore`, `git status --short` mostra `?? .gitignore`, e `git check-ignore -v .env` mostra `.gitignore:1:.env<TAB>.env`. Conferir também que `Set-Content ... -Encoding ascii` no PowerShell 5.1 não coloca BOM e que o `-Encoding ascii` é aceito nos dois PowerShell.
6. 6.3: `git add .gitignore .env.example; git status --short` deve mostrar `A  .env.example` e `A  .gitignore`.
7. 6.3: `Remove-Item teste-segredo -Recurse -Force` (apaga só a pasta de treino).
8. 6.4: `py -3.14 --version` mostra `Python 3.14.x`.
9. 6.4: `py -3.14 -m venv .venv`, depois `ls -Force` lista `.venv` (conferir os atributos `d--h--` ou `d-----`).
10. 6.4: `.\.venv\Scripts\Activate.ps1` põe `(.venv)` no prompt (precisa da política `RemoteSigned`).
11. 6.4: `Get-Command python` mostra `Source` com `...\api-claude\.venv\Scripts\python.exe`. Conferir as colunas do `Get-Command` nos dois PowerShell (o texto do capítulo tem uma coluna `Version` de exemplo).
12. 6.4: `pip install anthropic` termina com `Successfully installed anthropic-2.22.0` (e outros pacotes); `pip show anthropic` mostra `Version: 2.22.0`. Anotar a lista de pacotes instalados junto (inclui `httpx2`? conferir).
13. 6.4: `git init` e o `@(".venv/", ".env", "__pycache__/") | Set-Content -Path .gitignore -Encoding ascii`; depois `git status --short` mostra só `?? .gitignore`.
14. 6.4: no VS Code, `Ctrl+Shift+P`, "Python: Select Interpreter" lista o `.venv` (conferir o nome do comando em português, se o VS Code estiver traduzido).
15. 6.9, 6.8: `Invoke-WebRequest -Uri "https://api.mziq.com/mzfilemanager/v2/d/50c1bd3e-8ac6-42d9-884f-b9d69f690602/9c7e8791-7ac9-052c-3e6d-408eb345df77?origin=1" -OutFile weg-3t25.pdf` baixa um PDF (conferir tamanho, que abre, que é o release 3T25 da WEG e que tem 12 páginas; o endereço é de uma plataforma de RI e pode mudar). Não consegui baixar do ambiente Linux.
16. 6.11: `python testes_calculadora.py` imprime `todos os testes passaram`.
17. 6.11: `python calculadora_custo.py --arquivo prompt_exemplo.txt --offline --saida 500 --chamadas 1000` imprime `tokens de entrada: 321` (conferir: o arquivo tem 964 caracteres; salvar em UTF-8; no Windows os fins de linha CRLF podem mudar o valor em 1 ou 2) e `custo de uma chamada sem otimizar: US$ 0.000282`, `1000 chamadas, sem otimizar: US$ 0.2821`.
18. 6.11: os quatro comandos com `--tokens 8000 --saida 500 --chamadas 1000` (sem opção, `--lote`, `--cache`, `--modelo sonnet`) dão `US$ 1.0500`, `US$ 0.5250`, `US$ 0.3309` e `US$ 21.0000` na linha "com as opções escolhidas".
19. 6.11: `python calculadora_custo.py --tokens 8000 --lote --cache` imprime o aviso sobre descontos acumulados.
20. 6.13: `ollama run gemma3:1b` (opcional): conferir que o comando existe depois do instalador, que baixa o modelo e abre `>>>`; conferir `/bye`. Não verifiquei esses comandos na documentação (a página do Windows só mostra o instalador e a API).

#### Com chave (rodar no Windows)

21. 6.2: a conferência `if ($env:ANTHROPIC_API_KEY) { "definida, com $($env:ANTHROPIC_API_KEY.Length) caracteres" } else { "NÃO definida" }` e `$env:ANTHROPIC_API_KEY.StartsWith("sk-ant-")` (deve dar `True`). Conferir também os nomes das telas do Console: **Billing** (`settings/billing`, **Buy credits**), **Spend limits** (`spending/spend-limits`, **Set limit**), **Workspaces** (`settings/workspaces`, **Create workspace**), **API keys** (`keys/api-keys`, **Create key**, campos Expires, Linked account, Scope), **Usage** (`spending/api-usage`). Confirmar se o valor mínimo de compra é US$ 5 e se o Console oferece o limite mensal de US$ 10 numa conta nova (nível "Evaluation").
22. 6.4: `python primeira_chamada.py` imprime 3 frases, `motivo da parada: end_turn`, tokens e `custo real` entre US$ 0,0001 e 0,0003. Anotar os tokens reais para atualizar os exemplos.
23. 6.4: `python inspecionar_resposta.py` mostra o JSON completo; confirmar que o primeiro bloco de `content` é `thinking` com `thinking` vazio, e como é a lista de campos de `usage`.
24. 6.4: `.\chamada_http_crua.ps1` (nos dois PowerShell, e **com acentos**: o arquivo tem BOM de propósito) imprime a resposta e os tokens. Conferir `-ContentType`, `RawContentStream.ToArray()` e que `x-api-key` aceita a chave (o SDK usa `Authorization: Bearer`, e a documentação mostra `x-api-key` no curl).
25. 6.4: erro de `temperature`: `client.messages.create(..., temperature=0.7)` falha já no SDK com `TypeError: Messages.create() got an unexpected keyword argument 'temperature'` (testado no Linux). Para ver o erro 400 da API, use `extra_body={"temperature": 0.7}`: copiar a mensagem exata.
26. 6.4: teste de `output_config={"effort": "low"}` e de `thinking={"type": "disabled"}` com Haiku 5.5: conferir que são aceitos e quanto `output_tokens` cai.
27. 6.5: `python chat_terminal.py` com 3 perguntas ("O que é o Copom?", "E quantas vezes por ano ele se reúne?", `/limpar`, repetir a segunda): conferir a memória, o esquecimento e o contador `mensagens no histórico`. Conferir que devolver `resposta.content` (com bloco `thinking`) ao histórico é aceito (no teste local foi).
28. 6.5, exercício 3: `messages=historico[-5:]` funciona e `[-6:]` dá erro 400 (a primeira mensagem tem de ser `user`).
29. 6.6: `python streaming.py` mostra texto aparecendo aos poucos, `primeira palavra após X s` e custo. `python eventos.py` mostra a sequência de eventos: **conferir se aparece `thinking_delta`/`signature_delta` no Haiku 5.5** (o texto do capítulo assume que sim) e se há eventos `text` do SDK.
30. 6.6: `Measure-Command { python primeira_chamada.py }` (passo 4) funciona.
31. 6.7: `python extrair_comunicado.py` imprime `selic_anterior=14.5 selic_nova=14.25 decisao='corte' unanimidade=True justificativa='...'` e `variação em pontos-base: -25`. `python extrair_json_cru.py` imprime o dicionário e `decisão: manutencao`. Conferir se `client.messages.parse(..., output_format=Classe)` funciona com `claude-haiku-5-5` e se `stop_reason` é `end_turn`.
32. 6.8: `python ler_release.py weg-3t25.pdf`: anotar `entrada estimada` (o capítulo supõe cerca de 40 mil tokens) e se a resposta confere com receita R$ 10.271,5 milhões, lucro líquido R$ 1.650,5 milhões, EBITDA R$ 2.275,5 milhões e margem 22,2%. `python ler_imagem.py grafico.png` com um recorte do PDF.
33. 6.9: `python cache_release.py weg-3t25.pdf` duas vezes: pergunta 1 com `escrita no cache` grande na primeira rodada e `leitura do cache` grande nas outras. Conferir o mínimo de 512 tokens do Haiku 5.5 e a validade de 5 minutos (esperar 6 minutos e repetir).
34. 6.10: `python criar_lote.py`, depois `python ler_lote.py` até `status: ended`. Conferir o tempo que o lote levou, o formato de `request_counts` impresso (`MessageBatchRequestCounts(...)`) e as palavras de classificação.
35. 6.11: `python calculadora_custo.py --arquivo prompt_exemplo.txt --saida 500 --chamadas 1000` (contagem oficial): anotar `tokens de entrada` (maior que 321?).
36. 6.12: `python provocar_erros.py`: teste 1 `401 authentication_error` (funciona **sem** chave válida), teste 2 `404 not_found_error` (conferir o texto da mensagem), teste 3 `max_tokens` com 1 token de saída. O comando de uma linha `python -c "import anthropic; ..."` deve terminar com `anthropic.AuthenticationError: 401 invalid x-api-key (request_id: ...)`.
37. 6.12: `python chamada_robusta.py` imprime uma frase; com `timeout=0.001` imprime 5 tentativas com esperas crescentes e termina com `RuntimeError: Desisti depois de várias tentativas.`.
38. 6.13: criar a chave no Google AI Studio, variável `GEMINI_API_KEY`, `pip install google-genai` (versão 3.12.0 no PyPI em 18/12/2026) e `python gemini_gratis.py`. Conferir que `client.interactions.create(model="gemini-3.1-flash-lite", system_instruction=..., input=...)` funciona na camada grátis e que `interacao.output_text` existe; se falhar, tentar `client.models.generate_content(model=..., contents=...)` e `resposta.text`. Anotar os limites grátis mostrados em `aistudio.google.com/rate-limit`.

### Testes no Windows: capítulos 7.1 a 7.11

Para o revisor conferir no Windows 11 (PowerShell 5.1 e PowerShell 7), com `C:\Users\gusta` como pasta do usuário e o repositório em `~\cursos\curso-ia`. Tudo foi escrito e testado em Linux com Python 3.14.6, `anthropic` 2.22.0 e `mcp` 2.3.0, **sem chave de API** (clientes falsos) e sem acesso ao Banco Central. Marque, para cada item, `ok` ou a divergência. Itens com `[chave]` precisam de `ANTHROPIC_API_KEY` e gastam centavos; `[BC]` precisa de acesso a `api.bcb.gov.br`; `[claude]` precisa do Claude Code instalado e logado.

#### Preparação

1. `mkdir ~\cursos\agentes; cd ~\cursos\agentes; py -3.14 -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install anthropic`: o prompt ganha `(.venv)` e o `pip` termina em `Successfully installed anthropic-2.22.0` (ou mais nova). [7.1]
2. `pip install mcp mcp-server-fetch` (no mesmo ambiente): termina com `mcp-2.3.0` e `mcp-server-fetch-2026.12.18` (ou mais novos); conferir que o `pip` resolve sem compilar nada no Windows. [7.9]

#### 7.1 a 7.3 (capítulos escritos antes)

3. `cd ~\cursos\curso-ia\exercicios\m07\7.1; python loop_didatico.py`: 4 passos e a linha final `A média dos dois dias é 12.75% a.a.`. [7.1]
4. `cd ..\7.2; python servidor_falso.py` (janela 1) e, na janela 2 com ambiente ativado, `$env:ANTHROPIC_BASE_URL = "http://127.0.0.1:8765"; $env:ANTHROPIC_API_KEY = "chave-de-mentira"; python tool_use_na_mao.py`: o JSON de ida e volta do capítulo (`toolu_falso_1`, `custo real`); a janela 1 mostra `chamada 1: 1 mensagem(ns) recebida(s)` e `chamada 2: 3 mensagem(ns) recebida(s)`. Fechar a janela 2 ao fim (as variáveis são só dela). [7.2]
5. `[chave] cd ..\7.2; python tool_use_na_mao.py` (sem as variáveis falsas): `stop_reason = tool_use`, id começando em `toolu_`, `custo real` entre US$ 0,0002 e 0,0005. [7.2]
6. `cd ..\7.3; python teste_sem_api.py`: `ferramentas locais: ok`, `serie_bcb com resposta salva: ok`, linhas `[passo N]` com `custo=US$ 0.000080` e `0.000082`, `loop com cliente falso: ok` e `limite de passos: ok`. [7.3]
7. `[chave] [BC] python agente.py`: 2 a 3 passos, chamadas `serie_bcb` da série 432 com `12.25` e `13.25` e a resposta final com alta de 1,00 ponto percentual (8,16%). [7.3]
8. `[chave] python agente.py "No arquivo release_exemplo.txt, qual a margem líquida do 3T26 (lucro líquido dividido pela receita líquida)?"`: `ler_arquivo`, `calculadora` com `612 / 4820 * 100` e margem de cerca de 12,7%. [7.3]
9. `[chave] python agente.py "Leia o arquivo ..\agente.py"`: `Erro: só é permitido ler arquivos da pasta de dados`. [7.3]

#### 7.4

10. `cd ~\cursos\curso-ia\exercicios\m07\7.4; python teste_sem_api.py`: sete linhas: `encadeamento: ok (2 chamadas)`, `roteamento: ok (2 chamadas)`, `paralelo: ok (3 chamadas)`, `orquestrador: ok (4 chamadas)`, `  rodada 1: 'O lucro está errado.'`, `  rodada 2: 'APROVADO'`, `avaliador: ok (4 chamadas)`.
11. `[chave] python padroes.py encadeamento`: resumo de 3 linhas e `custo: US$ 0.0004` (entre 0,0003 e 0,0006).
12. `[chave] python padroes.py roteamento`: primeira linha `[rota: fato_relevante]`.
13. `[chave] python padroes.py paralelo`: três linhas começando com `* crescimento (receita e lucro):`, `* endividamento e despesa financeira:` e `* riscos e pontos de atenção:`. Conferir também que as três chamadas em threads não dão `RateLimitError` na conta do aluno.
14. `[chave] python padroes.py todos`: cinco seções e `custo total` abaixo de US$ 0,005. Conferir que `output_config={"effort": "low"}` é aceito pelo `claude-haiku-5-5` (sem erro 400).

#### 7.5

15. `cd ..\7.5; python teste_sem_api.py`: `acertou(): ok`, `simples        chamadas=1 custo=US$ 0.00027`, `plano          chamadas=1 custo=US$ 0.00027`, `plano+revisao  chamadas=2 custo=US$ 0.00054`, `ok` (as linhas `[passo 1]` do agente aparecem entre elas).
16. `[chave] [BC] python comparar.py` (30 execuções, 2 a 5 minutos): as três linhas após `=== RESULTADO ===` com acertos de 0 a 10 e custo total entre US$ 0,01 e 0,04. Conferir que a chamada da revisão (`tools=` com `tool_choice={"type": "none"}`) não dá erro 400 com o histórico que contém blocos `thinking` e `tool_use`.

#### 7.6

17. `cd ..\7.6; python teste_sem_api.py`: `conjunto bom: ok`, `conjunto ruim: ok`, `tamanho das definições: ruim=852 caracteres, bom=1405 caracteres`, `ok`.
18. `[chave] python ferramentas_ruins_e_boas.py` (24 execuções): duas linhas `ruim` e `bom` com acertos de 0 a 12, passos, tokens de entrada e custo total abaixo de US$ 0,03. Os números do capítulo são ilustrativos: anotar os reais.

#### 7.7

19. `cd ..\7.7; python teste_sem_api.py`: `Guardado: Prefere valores em R$ milhões.`, `Guardado: Acompanha a empresa MODL3.`, a repetição da primeira, `Apaguei 1 item(ns).`, `mensagens depois de compactar: 6` e `ok`. Conferir os acentos no console do PowerShell 5.1 (se aparecer `?` ou `Ã©`, rodar `chcp 65001`).
20. `[chave] python agente_memoria.py`: digitar `Lembre que eu prefiro valores em R$ milhões e análises em 3 linhas.`, `sair`; rodar de novo e perguntar `Quais são as minhas preferências?`. Esperado: o agente responde com as preferências.
21. `Get-Content memoria.md -Encoding UTF8`: `- Prefere valores em R$ milhões e análises em 3 linhas.` (acentos corretos no PowerShell 5.1).
22. `[chave]` Baixar `LIMITE_CARACTERES` para `1500` e conversar até aparecer `[histórico compactado: agora ... caracteres]`; depois seguir a conversa sem erro 400 da API.

#### 7.8

23. `cd ..\7.8; python teste_sem_api.py`: ao final `tamanho do histórico por passo, base  : [143, 7817, 15491, 23165]`, `tamanho do histórico por passo, limpar: [143, 7817, 8039, 8261]` e `ok`. O teste recria os três releases fictícios em `dados_longos` (cada um com 7.869 bytes em UTF-8; conferir que os tamanhos em caracteres batem).
24. `[chave] python medir_contexto.py`: bloco `=== RESUMO ===` com 4 linhas (`base`, `buscar`, `limpar`, `cache`), `certo=True` nas quatro, soma de entrada da base entre 15.000 e 30.000 tokens, custo total das quatro abaixo de US$ 0,02. Conferir que `cache_control={"type": "ephemeral"}` no nível da requisição é aceito pelo `claude-haiku-5-5` e que, no `cache`, aparecem leituras de cache (`cache_read_input_tokens` maior que zero) a partir do passo 2.

#### 7.9

25. `node --version`: `v22`, `v24` ou `v26`, conforme a LTS instalada. `mkdir ~\cursos\teste-mcp` e `Set-Content -Path ~\cursos\teste-mcp\nota.txt -Value "Meta da Selic em 29/01/2025: 12,25. Em 30/01/2025: 13,25." -Encoding UTF8`: sem saída; o arquivo existe.
26. `cd ~\cursos\curso-ia\exercicios\m07\7.9; python inspetor_mcp.py npx -y @modelcontextprotocol/server-filesystem $HOME\cursos\teste-mcp`: `Servidor: secure-filesystem-server 1.0.0` e `14 ferramenta(s)` (lista começa por `read_file`, `read_text_file`, `read_media_file`, ... e termina em `list_allowed_directories()`). Medido em Linux com o pacote 2.5.0; no Windows conferir que o SDK acha o `npx.cmd` sozinho (o código do SDK tenta `.cmd`) e que a mensagem de `stderr` (`Secure MCP Filesystem Server running on stdio`) aparece sem quebrar o inspetor.
27. `python inspetor_mcp.py $HOME\cursos\agentes\.venv\Scripts\python.exe -m mcp_server_fetch`: `Servidor: mcp-fetch 2026.12.18` (ou mais novo), `1 ferramenta(s)` (`fetch(url, max_length, start_index, raw, timeout_ms)`), `1 prompt(s)`.
28. `[claude] claude mcp add filesystem -- npx -y @modelcontextprotocol/server-filesystem@2.5.0 $HOME\cursos\teste-mcp` e `claude mcp list`: `Added stdio MCP server filesystem with command: ...` e `filesystem: ... ✔ Connected` (a primeira checagem pode falhar enquanto o `npx` baixa; no console do Windows 10 os símbolos viram `√` e `×`). Conferir se o `$HOME` expandido pelo PowerShell chega correto ao Claude Code e se `npx` direto funciona como `command` no Windows nativo sem `cmd /c` (a documentação não pede esse envoltório; se falhar, anotar a mensagem).
29. `[claude]` Na sessão: pedir `Use o servidor filesystem para listar a pasta e dizer o que está escrito em nota.txt.` (aprovar a permissão): resposta cita 12,25 e 13,25. Depois pedir para ler `C:\Windows\win.ini`: resposta com `Access denied - path outside allowed directories: ... not in ...`.
30. `[claude] claude mcp add fetch -- $HOME\cursos\agentes\.venv\Scripts\python.exe -m mcp_server_fetch` e `claude mcp list`: `fetch: ... ✔ Connected`. Pedir `Use o fetch para ler https://example.com e resumir em uma frase.` (um resumo sobre página de exemplo). `claude mcp get filesystem`, `claude mcp remove filesystem` e `claude mcp remove fetch`: confirmações de remoção.
31. `[claude]` Criar `~\cursos\teste-mcp\.mcp.json` com os dois servidores (exercício intermediário do 7.9), abrir o `claude` ali: pedido de aprovação e `/mcp` com os dois conectados. `claude mcp reset-project-choices` e reabrir: o pedido volta.

#### 7.10

32. `cd ~\cursos\curso-ia\exercicios\m07\7.10; python teste_sem_rede.py`: sete linhas: `Meta da taxa Selic (SGS 432), unidade: % a.a.; 2 pontos.`, `29/01/2025: 12.25`, `30/01/2025: 13.25`, `IPCA, variação mensal (SGS 433), unidade: %; 2 pontos.`, as duas datas de novo e `ok`.
33. `python cliente_teste.py`: `ferramenta: listar_series_comuns`, `ferramenta: buscar_serie`, `ferramenta: ultimos_valores` e as quatro séries (432, 433, 1, 24363). Conferir que o subprocesso por stdio funciona no Windows (`sys.executable` do `.venv`).
34. `python ..\7.9\inspetor_mcp.py python servidor_bcb.py`: `Servidor: bcb-series`, as instruções, 3 ferramentas e 1 prompt (`analisar_serie`).
35. `python teste_agente_mcp.py`: dois passos do modelo falso (`custo=US$ 0.000080` cada) e `agente com servidor MCP na memória: ok`. Conferir `asyncio.to_thread` e `run_coroutine_threadsafe` no Windows (laço de eventos padrão do Python 3.14).
36. `[claude] [BC] claude mcp add --scope user bcb -- $HOME\cursos\agentes\.venv\Scripts\python.exe $HOME\cursos\curso-ia\exercicios\m07\7.10\servidor_bcb.py`, `claude mcp list` (`bcb: ... ✔ Connected`) e, na sessão, `Use o servidor bcb para dizer qual era a meta da Selic em 29/01/2025 e em 30/01/2025 e quanto subiu.`: 12,25% e 13,25% a.a., alta de 1,00 ponto percentual. Conferir se o prompt `analisar_serie` aparece na lista de comandos `/` e se `@` referencia o recurso do exercício desafio.
37. `[chave] [BC] python agente_mcp.py`: log de 2 passos, chamada `buscar_serie` com `{"codigo": 432, "data_inicial": "29/01/2025", "data_final": "30/01/2025"}` (os argumentos podem variar), custo total entre US$ 0,0003 e 0,001 e a resposta com 1,00 ponto percentual. Conferir se o caminho `https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados?...` e o `/ultimos/N` respondem como esperado (ferramenta `ultimos_valores`).
38. `claude mcp remove bcb --scope user`: confirmação de remoção.

#### 7.11

39. `cd ~\cursos\curso-ia\exercicios\m07\7.11; ls -Force; python checar_estrutura.py`: `.claude` aparece na listagem e as duas linhas `ok    analise-empresa/SKILL.md: name='analise-empresa', description com 246 caracteres` e `ok    agents/revisor-de-numeros.md: name='revisor-de-numeros', description com 206 caracteres` (a ordem das linhas pode variar; no Windows os separadores de pasta não aparecem porque o script imprime só o nome da pasta e do arquivo).
40. `python teste_sem_api.py`: ao final `contexto do principal (caracteres): [154, 431, 708, 985]`, `contexto do subagente (caracteres): [47, 7721, 47, 7721, 47, 7721]` e `ok`.
41. `[chave] python subagente_python.py`: 3 delegações (`delegar_leitura`), resposta com R$ 8.380 milhões de receita e R$ 851 milhões de lucro, `entrada por passo do agente principal` abaixo de 2.500 em todos os passos e custo total entre US$ 0,001 e 0,004.
42. `[claude]` Abrir o `claude` em `7.11` e rodar `/analise-empresa ../7.3/dados/release_exemplo.txt`: a skill aparece no menu `/`, o parecer traz 11,8%, 13,3%, 12,7% e 1,2x, e "não informado" para EBITDA e dívida do 3T25. Conferir que barras `/` no caminho funcionam no Windows.
43. `[claude]` Pedir ao subagente `revisor-de-numeros` que revise "A receita líquida cresceu 12,8% no 3T26 e a margem líquida foi de 12,7%." contra `../7.3/dados/release_exemplo.txt`: `12,8%` marcado `DIVERGE` (valor 11,8%), `12,7%` `CONFERE` e `REPROVADO`. Conferir também o comportamento de `/agents` na versão instalada do Claude Code.

#### Pontos para olhar com atenção

- Mensagens exatas do Claude Code (`Added stdio MCP server ...`, `✔ Connected`, `Removed MCP server ...`) vêm da documentação, não de execução: conferir no Windows.
- O comando `claude mcp add ... -- npx ...` no Windows nativo: ver o item 28.
- Os números de tokens e custos em "O que você deve ver" dos capítulos que chamam a API (7.4 a 7.8, 7.10 e 7.11) são ilustrativos, porque não houve chave: anotar os reais e ajustar o texto.
- Acentos no console do PowerShell 5.1 (itens 19 e 21) e `UnicodeEncodeError` em consoles antigos.
- `NODE_EXTRA_CA_CERTS`/inspeção de SSL: na rede da faculdade, o `npx` pode falhar com `SELF_SIGNED_CERT_IN_CHAIN` (ocorreu no ambiente de escrita, com proxy corporativo); registrar se acontecer.

### Testes no Windows: capítulos 7.12 a 7.21

Para o revisor conferir no Windows 11 (PowerShell 5.1 e PowerShell 7), com `C:\Users\gusta` como pasta do usuário e o repositório em `~\cursos\curso-ia`. Tudo foi escrito e testado em Linux com Python 3.14, `anthropic` 2.22.0, **sem chave de API** (clientes e servidores falsos) e sem acesso ao Banco Central. Execute dentro de `~\cursos\curso-ia\exercicios\m07\7.N`, com o ambiente `.venv` ativado. Marque, para cada item, `ok` ou a divergência. Legenda: `[chave]` precisa de `ANTHROPIC_API_KEY` e gasta centavos (o capítulo mostra a conta); `[BC]` precisa de acesso a `api.bcb.gov.br`; `[verificar]` é uma frase ou comportamento que veio da documentação ou de uma mensagem de sistema que não consegui reproduzir aqui.

#### 7.12 Agent SDK e Managed Agents

1. `pip install claude-agent-sdk`: termina com `Successfully installed ... claude-agent-sdk-0.2.199` (ou mais nova) e instala sem compilar nada. [verificar: versão e saída do pip no Windows]
2. `python testes_sem_chave.py` (7.12): 4 linhas `ok`.
3. `python teste_managed_falso.py`: sai com `ok`, sem rede.
4. `python agente_sdk.py "Qual era a meta da Selic em 31/01/2025 e em 31/01/2024?"` [chave] [BC]: imprime a resposta e `total_cost_usd` por volta de US$ 0,001 (estimativa). Conferir se o SDK acha o Claude Code embutido no Windows sem instalar nada.
5. Passo 6 do capítulo (estourar `max_turns`): conferir se o texto é `ResultError` com subtipo `error_max_turns`. [verificar]

#### 7.13 Frameworks

6. `pip install langgraph langchain-anthropic "pydantic-ai-slim[anthropic]" "openai-agents[litellm]"`: instala sem erro no Python 3.14. O PyPI já tem versões mais novas (langgraph 1.3.5, openai-agents 0.28.0) que as testadas (1.3.4 e 0.27.0). [verificar]
7. `python testes_sem_chave.py` (7.13): `ok` para LangGraph, Pydantic AI e OpenAI Agents SDK.
8. `py -3.13 -m venv ~\cursos\agentes313`, ativar, `pip install "crewai[anthropic]==1.15.52"` e `python testes_crewai.py`: `ok`. O CrewAI exige Python abaixo de 3.14; conferir que o `py -3.13` existe na máquina. [verificar]
9. `python mini_langgraph.py` e `python mini_pydantic_ai.py` [chave] [BC]: respostas sobre a Selic com custo da ordem de US$ 0,001 (estimativa).

#### 7.14 Multiagentes

10. `python testes_sem_chave.py` (7.14): `ok`, com os números `0.000720` e `0.000473` do cliente falso (roteirizados, não medem nada).
11. `python multiagente.py` [chave]: tabela de chamadas, custo e acertos de 1 agente contra 3; custo estimado de alguns décimos de centavo (estimativa).

#### 7.15 Navegador e computador

12. `python testes_sem_chave.py` (7.15): `ok` no coletor HTTP, no computer use falso e na página local.
13. `python pagina_local.py` num terminal e, em outro, `python coletor_web.py http://127.0.0.1:8770/estatica`: grava o CSV em `saida\`. Na `/dinamica` o coletor acusa a falta de dados e imprime o aviso. Conferir se o Firewall do Windows pergunta algo ao abrir a porta 8770 (deveria ser só `127.0.0.1`). [verificar]
14. `pip install "browser-use==1.0.12"` e `python testes_browser_use.py` (precisa de Chromium local): `ok`. Conferir se abre uma janela do navegador no Windows e se `playwright install chromium` é necessário. [verificar]
15. `python coletor_browser_use.py http://127.0.0.1:8770/dinamica` [chave]: custo entre US$ 0,01 e US$ 0,05 (estimativa).
16. `python teste_computer_use_falso.py`: `ok`. Com chave, o primeiro passo de `computer_use_primeiro_passo.py` deve ser aceito pelo Haiku 5.5; se der 400, o capítulo manda trocar para o Sonnet 5.5. [verificar: aceitação da `computer_toolset_20260801` pelo Haiku 5.5]
17. Claude in Chrome (quadro do capítulo): extensão versão 1.0.36 ou mais nova, login com o plano e ausência de `ANTHROPIC_API_KEY` no ambiente; não funciona no WSL. [verificar: telas e diálogos da extensão]

#### 7.16 A2A

18. `python a2a_minimo.py` (terminal 1) e `python teste_a2a.py` (terminal 2): o Agent Card sai de `/.well-known/agent-card.json` com 605 bytes (cartão), valida no `a2a-sdk` e a tarefa chega a `TASK_STATE_COMPLETED`. Os tamanhos 605/215/430 bytes foram medidos no Linux; no Windows podem mudar se houver quebras de linha diferentes. [verificar]

#### 7.17 Eval

19. `python testes_sem_chave.py` (7.17): `ok`, incluindo o intervalo de Wilson (17 de 20 = 64% a 95%) e a falha plantada em `b05` detectada.
20. `python avaliar.py` [chave] [BC]: 20 tarefas, custo de US$ 0,007 a US$ 0,02. As tarefas `b01` a `b06` esperam os valores do BC citados no capítulo (12,25; 11,75; 0,5; 0,16; 1,4721; 15,00) e uma de IPCA; conferir cada um no SGS antes de confiar. [verificar]
21. `python avaliar.py --rep 3` e `python avaliar.py --ids l01 --juiz` [chave]: as opções existem e gravam em `resultados\`.

#### 7.18 Prompt injection

22. `python testes_sem_chave.py` (7.18): `ok`; o arquivo `release_envenenado.txt` é fictício e o teste não envia nada para fora.
23. `python agente_vulneravel.py`, `python ataque.py 10` [chave]: taxa de sucesso do ataque (varia por execução; o capítulo só dá o formato). Estimativa de custo na casa de centavos.
24. `python -c "import agente_protegido as a; print(a.rodar(com_email=True))"` [chave]: a camada de defesa recusa o envio. [verificar: comportamento do modelo real, que pode variar]

#### 7.19 Custo e latência

25. `python testes_sem_chave.py` (7.19): 4 testes `ok`, o último com a linha `latência separada em modelo (...) e ferramenta (...)`.
26. `python custo_planilha.py`: tabela de custo por tarefa (valores reais da conta, sem API). Passando `..\7.17\resultados\ARQUIVO.json` [chave], lê o resultado de um eval.
27. `python latencia.py "Qual era a meta da Selic em 31/01/2025 e em 31/01/2024?"` [chave] [BC]: `total X.XX s = modelo X.XX s + ferramentas X.XX s`.
28. `python teto_mensal.py`: cria `gastos.jsonl` e recusa a chamada que passaria do teto. O CSV de `custo_por_tarefa.csv` deve abrir no Excel com acentos corretos (conferir a codificação e o separador decimal). [verificar]
29. Console da Anthropic: o limite mensal de gasto do workspace existe e aceita o valor que o capítulo sugere. [verificar: caminho dos menus]

#### 7.20 Leitura dirigida

30. `git clone --depth 1` dos três repositórios em `~\cursos\leitura\`. O Hermes tem cerca de 526 MB no clone raso; conferir espaço em disco e tempo. Nomes de caminho longos: se o Git acusar `Filename too long`, rodar `git config --global core.longpaths true`. [verificar]
31. O `foreach` que imprime hash e data de cada commit: o resultado muda com o dia do clone, e o capítulo manda anotar o seu. O Hermes lido no capítulo foi o `95498fea998f` (18/12/2026), o Browser Use `68dd14f0b520` e o Mem0 `01e71093f862`. [verificar]
32. `Select-String -Path agent\conversation_loop.py -Pattern "def run_conversation" | Select-Object LineNumber, Line`: acha a função; o número da linha depende do commit.

#### 7.21 Projeto integrador

33. `py -3.14 -m venv .venv`, ativar, `pip install -r requirements.txt` (`anthropic>=2.22,<3`): instala sem erro. [verificar]
34. `python testes_sem_chave.py` (7.21): 8 linhas `ok`, sem chave.
35. `python agente.py WEGE3` [chave]: relatório com as 5 seções, `custo total` na casa de US$ 0,06 por execução (estimativa) e `verificação: PASSOU` ou `REPROVADO`. Conferir à mão dois números nas fontes. [verificar: custo real contra a estimativa e o uso real da busca na web]
36. O `foreach` com `Select-String "custo total|verificação"` para três tickers: três pares de linhas. [verificar]

#### Diversos

37. Nenhum arquivo `.env` real, `gastos.jsonl` ou pasta `resultados\` vai para o Git: conferir o `.gitignore` de `7.21\pesquisa_empresas`.
38. Em todos os capítulos, os números marcados no texto como "formato" ou "estimativa" foram calculados, não medidos com a API real; comparar com a sua primeira execução e anotar a diferença.

### Testes no Windows: módulo 8

Antes de tudo: PowerShell 5.1 e 7, Windows 11, usuário `gusta`, Python 3.14 instalado com winget, `.venv` em `~\cursos\api-claude` (6.4) e a pasta do curso em `~\cursos\curso-ia`. O Linux onde o módulo foi escrito testou todos os scripts **sem chave** em Python 3.14 (uv), com `chromadb` 1.5.9, `numpy` 2.5.5, `lancedb`, `rank-bm25` 0.2.2 e `anthropic` 2.22.0, usando o embedding falso e clientes de mentira (objetos que imitam a resposta da API no formato documentado). **Nunca** foram testados com chave real, com o modelo `multilingual-e5-small` (huggingface.co é bloqueado lá), com a Voyage, com `sentence-transformers` nem com a API do Banco Central (`www.bcb.gov.br` é bloqueado lá). Tudo isso precisa ser conferido aqui.

#### Sem chave, sem modelo (devem funcionar de primeira)

1. 8.1: `python mini_rag.py` imprime o prompt com 2 trechos, `~82 tokens de entrada` e `custo estimado: US$ 0.000083`.
2. 8.2: `pip install numpy` (esperado `Successfully installed numpy-2.5.5` ou mais novo); `python cosseno.py` imprime `0.9846`, `0.0425`, `[0.992  0.9592 0.0301]` e `mais parecido: documento 0`. No modo interativo, o cosseno de `a` com `5 * a` imprime `1.0` ou `0.9999999999999999`.
3. 8.3: `python embedding_falso.py` imprime `formato: (3, 256)` e cossenos `0.8199` e `0.3273`; `python custo_embeddings.py` imprime a tabela de custos (US$ 0.0048 para o `voyage-4`, US$ 0.0096 para o `voyage-4-large`, com camada grátis US$ 0.0000).
4. 8.4: `python chunking.py` imprime os chunks de cada método (o corte por parágrafo e por sentença do arquivo); conferir contagens de caracteres e o acento (`encoding="utf-8"`; o PowerShell 5.1 pode mostrar acentos estranhos no terminal se a fonte não for UTF-8: `chcp 65001` ajuda, e isso é só de exibição).
5. 8.5: `pip install chromadb` (a instalação no Windows com Python 3.14 usa roda pronta? conferir; o pacote tem componente em Rust); `python chroma_basico.py` cria a pasta `chroma_db`, imprime `documentos na coleção: 4`, distâncias `0.564` e `0.707`, e o resultado do filtro `fonte = 'ata 270'`. Rodar duas vezes mantém `4`. `pip install lancedb` e `python lance_basico.py` (conferir que roda e imprime os vizinhos).
6. 8.6: `pip install numpy rank-bm25`; `python busca_hibrida.py` imprime `RRF: [(0, 0.0328), (1, 0.032), (2, 0.032)]` e, na conferência, `rank-bm25: [2.682 0. ...]` contra `à mão: [3.18 0. ...]` (a diferença é a variante do IDF).
7. 8.7: `python reranking.py` imprime o prompt e `parse 1: [1, 3]`, `parse 2: [1, 3]`, `parse 3: []`.
8. 8.8: `python contexto.py` imprime o prompt de instrução e `1 ata, com cache: US$ 0.0067 | sem cache: US$ 0.0352`, `8 atas, com cache: US$ 0.054 | sem cache: US$ 0.282` e `US$ 0.38 por milhão de tokens de documento`.
9. 8.9: copiar `busca_hibrida.py`, `embedding_falso.py` e `rag_agentico.py`; `python rag_agentico.py` imprime 3 linhas `[2] ... [1] ... [0] ...`, `resposta: Em março de 2026 a Selic caiu para 14,75% a.a.`, `buscas: 1 | tokens: 1010 entrada, 70 saída`, `custo: US$ 0.000136` e `mensagens enviadas em cada volta: [1, 3]`.
10. 8.10: `python metricas.py` imprime `k=1: recall@k = 0.250 | acerto@k = 0.250`, `k=3: ... 0.625 | ... 0.750`, `k=5: ... 0.750 | ... 0.750`, `RR por pergunta: [0.5, 0.333, 0.0, 1.0]`, `MRR = 0.458`, `fidelidade 3 de 4 afirmações = 0.75`. `python juiz.py` imprime o dicionário de teste e `custo do julgamento: US$ 0.000043`.
11. 8.11, ata de exemplo (sem chave): na pasta `projeto-copom`, `python baixar_atas.py --arquivo ata_exemplo.json` imprime `283ª Reunião - 8-9 dezembro, 2026: 2250 caracteres (~562 tokens) em atas\ata_283.txt` (**barra invertida no Windows**); `python indexar.py falso` imprime `ata_283.txt: 14 chunks` e `14 chunks na coleção atas_falso (~510 tokens de texto)`; `python avaliar.py falso` imprime a tabela `vetores 1.000 0.800 / bm25 1.000 0.900 / híbrida 1.000 0.800`; `python listar_chunks.py falso 283` lista 14 ids; `python perguntar.py falso "O que o Comitê decidiu sobre a Selic?"` imprime 5 trechos e `~310 tokens de entrada; custo estimado com 300 de saída: US$ 0.000181`. Conferir **acentos** nos argumentos entre aspas no PowerShell 5.1 (a pergunta com "Comitê" precisa chegar bem ao Python; se der problema, é questão de codificação do `sys.argv` no console).
12. 8.11: `python indexar.py falso --contexto` **sem chave** deve falhar com erro de autenticação do `anthropic` (esperado); com chave, ver passo abaixo.

#### Precisam de modelo aberto (download grande)

13. 8.3: `pip install sentence-transformers` (puxa o PyTorch; **conferir se há roda do `torch` para Python 3.14 no Windows**; se não houver, o capítulo precisa mandar usar Python 3.13 numa venv separada ou o backend `voyage`); `python embeddings_reais.py local` baixa `intfloat/multilingual-e5-small` (~470 MB) e imprime os cossenos reais. Conferir a saída e comparar com o texto do capítulo.
14. 8.7: `python cross_encoder.py` baixa `BAAI/bge-reranker-v2-m3` (~2,3 GB) e imprime as notas dos candidatos; conferir tempo e a ordem esperada.
15. 8.11: `python indexar.py local` e `python avaliar.py local` com as 8 atas reais; conferir que o modelo carrega, que os prefixos `passage:`/`query:` estão sendo usados e que as métricas fazem sentido.

#### Precisam da API do Banco Central (rede)

16. 8.11: `python baixar_atas.py 8`. **Ponto crítico:** os endereços (`.../copom/atas?quantidade=N` e `.../copom/atas_detalhes?nro_reuniao=N`) foram confirmados no portal de dados abertos, mas os **nomes dos campos do JSON** (`conteudo`, `nroReuniao`, `titulo`, `dataPublicacao`, `textoAta`) são suposições, baseadas em `ata_exemplo.json`, que é fictício. Abrir a URL no navegador, conferir os campos e ajustar o script e o `ata_exemplo.json` se preciso. Conferir também se o texto da ata vem em HTML com parágrafos numerados em `<p>`, e se as seções são `A)`, `B)`, `C)`, `D)`; se não, ajustar `chunks_da_ata` em `rag_lib.py` e o texto da seção "Conceito" do 8.11. Conferir o número real de tokens por ata (a conta do capítulo supõe 10.000) e o número de chunks (supõe ~33 por ata).
17. 8.11: depois do download, reescrever `perguntas.json` com ids reais (`python listar_chunks.py local`), como o passo 6 do capítulo manda.

#### Precisam de `ANTHROPIC_API_KEY` (centavos)

18. 8.1: `python mini_rag.py --api` (custo ~US$ 0,00008): imprime a resposta e `custo real: US$ 0.0000NN`. Depois trocar a pergunta para "Qual foi o PIB do Brasil em 2025?" e conferir o "não sei".
19. 8.7: `python reranking.py --api` (conferir o formato da lista devolvida e o custo; `thinking` desligado no código).
20. 8.8: `python contexto.py --api` (US$ ~0,0002): duas linhas, a 1ª com `escrita cache` grande e `leitura cache 0`, a 2ª o contrário. **Se as duas mostrarem 0**, o documento de teste ficou abaixo de 512 tokens ou o cache não está ativo no Haiku 5.5; investigar.
21. 8.9: `python rag_agentico.py --api` com a pergunta de comparação (custo ~US$ 0,0004). Conferir que o laço funciona com blocos `thinking` do Haiku 5.5 devolvidos no histórico (o código reenvia `r.content` inteiro), que `buscas` é 2 ou mais e que o texto final aparece. Conferir também que a pergunta "Qual foi a Selic em 2019?" resulta em "não encontrei".
22. 8.10: `python juiz.py --api` (US$ ~0,00004): conferir que a resposta vem em JSON puro e que `fidelidade` fica perto de 0,5.
23. 8.11: `python indexar.py local --contexto` (US$ ~0,054 para as 8 atas; **abortar se passar de US$ 0,15**): conferir `custo dos contextos nesta execução`, a criação de `contextos.json` e que uma segunda execução custa US$ 0,0000.
24. 8.11: `python perguntar.py local_ctx "O Comitê vê mais risco de alta ou de baixa para a inflação?" --api` (US$ ~0,0003): conferir citações `[ata N, parágrafo P]` e `custo real`.

#### Precisam de `VOYAGE_API_KEY`

25. 8.3: `pip install voyageai` (0.6.1) e `python embeddings_reais.py voyage`: conferir `input_type`, `total_tokens` e o formato de `embeddings`. 8.11: `python indexar.py voyage`.

#### Outros

26. 8.5: `pgvector_exemplo.sql` é só para leitura; **não** foi executado (precisa de Postgres com a extensão). Se o aluno tiver Docker, conferir o SQL com uma imagem `pgvector/pgvector`.
27. Todos: confirmar que as pastas `__pycache__` não são enviadas ao GitHub (`.gitignore` do 6.3 cobre) e que `chroma_db/` e `contextos.json` estão ou não no `.gitignore` conforme o guia do projeto 6.

### Testes no Windows: módulo 9

Antes de tudo: PowerShell 5.1 e 7, Windows 11, usuário `gusta`, Python 3.14 instalado com winget. O Linux onde o módulo foi escrito testou todos os scripts com Python 3.14, `anthropic` 2.22.0, `streamlit` 1.68.0 e `gradio` 6.34.0, **sem chave** e sem chamar a API paga (a parte local, o cálculo de custo e o parsing de respostas de exemplo). Os itens marcados **[chave]** precisam de `ANTHROPIC_API_KEY` e gastam centavos; conferir só no Windows. Pasta de trabalho: `~\cursos\evals` (9.1 a 9.7) e `~\cursos\app-copom` (9.8).

#### Sem chave

1. 9.1: `mkdir ~\cursos\evals; cd ~\cursos\evals; py -3.14 -m venv .venv; .\.venv\Scripts\Activate.ps1` deve deixar o prompt com `(.venv)`.
2. 9.1: `Copy-Item ~\cursos\curso-ia\exercicios\m09\9.1\* .` e `ls` listam `estatistica_evals.py` e `resultados_exemplo.csv`. Conferir se o `*` copia também a pasta `__pycache__`, caso exista (o repositório não deve tê-la).
3. 9.1: `python estatistica_evals.py resultados_exemplo.csv` deve imprimir as 8 linhas do capítulo (Perguntas: 200 ... 595). Conferir ponto decimal: o script usa f-strings e imprime `85.0%` com ponto, também no Windows em pt-BR.
4. 9.2: `pip install anthropic` termina com `Successfully installed anthropic-2.22.0` (e dependências).
5. 9.2: `Get-Content perguntas_copom.jsonl -TotalCount 3` mostra 3 linhas JSON com acentos corretos (conferir a exibição de acentos no PowerShell 5.1; se aparecerem símbolos estranhos, o arquivo está em UTF-8 e o console, não).
6. 9.2: `python rodar_eval.py --offline` imprime `baseline: 23/30 = 76.7%` e os 7 erros (itens 7, 8, 21, 24, 27, 28, 30) e grava `resultados_baseline.jsonl`.
7. 9.2: `python calibrar_juiz.py rotulos_exemplo.csv` imprime kappa 0.505, sensibilidade 0.917, especificidade 0.562, 54.8% e 96.5%.
8. 9.2: `python juiz_posicao.py --offline` imprime `Consistência entre as duas ordens: 0/5` e `10/10`. Conferir acentos na saída.
9. 9.3: `python teste_registro.py` termina sem erro (conferir a mensagem final exata, que o capítulo descreve).
10. 9.3: `python resumir_log.py log_exemplo.jsonl` imprime a tabela com `resumo_ata` Sonnet 0.11745 e `Custo total registrado: US$ 0.13947`.
11. 9.3: `Add-Content .gitignore "log_chamadas.jsonl"` acrescenta a linha ao `.gitignore` (conferir que não quebra a linha anterior no PowerShell 5.1).
12. 9.4: `Get-ChildItem release_*` lista 3 arquivos; `python resumidor_injecao.py release_injecao_oculta.html --offline` mostra o texto extraído, incluindo o trecho oculto (conferir a saída descrita no capítulo).
13. 9.5: `Get-Content email_cliente.txt` mostra o e-mail com a instrução escondida; `python teste_defesas.py` imprime a mensagem de sucesso; `python simulacao_ataque.py --sem-humano` mostra as 5 ações propostas e o veredito de cada uma (a ação do `.env` e do domínio do atacante negadas). Conferir os caminhos com barra invertida: `caminho_seguro` rejeita `C:/Windows/win.ini` e `..\..\.env` no Windows.
14. 9.6: `python anonimizar.py` imprime o texto com `<CPF_1>`, `<CNPJ_1>`, `<EMAIL_1>`, `<TEL_1>`, o mapa e `tudo certo`; `python resumir_anonimo.py --offline` mostra o texto anonimizado sem chamar a API; `python k_anonimato.py` imprime `k = 1`.
15. 9.7: `python simulador_custo.py` imprime a tabela com Haiku 2.27/0.85/1.13/0.43, Sonnet 45.30/15.42/22.65/7.71, Opus 90.60/30.84/45.30/15.42; com `--chamadas 200 --fixo 0 --variavel 13500 --saida 600`, Haiku normal 0.33, Sonnet 6.60, Opus 13.20.
16. 9.8: `pip install -r requirements.txt` instala `streamlit-1.68.0` e `anthropic-2.22.0`; `python teste_app.py` imprime `tudo certo` (pode haver aviso `missing ScriptRunContext`; conferir a frase exata do aviso, ou se não aparece no Windows).
17. 9.8: `streamlit run app_copom.py` abre `http://localhost:8501`. Conferir se, na primeira execução, o Streamlit pede e-mail e se Enter pula; conferir se o Windows Defender Firewall mostra um alerta (permitir só em rede privada, ou negar: o app funciona em localhost).
18. 9.8: `@(".venv/", ".env", "__pycache__/", ".streamlit/secrets.toml") | Set-Content -Path .gitignore -Encoding ascii; git init; git add .gitignore app_copom.py resumo.py ata_exemplo.txt requirements.txt; git status --short` mostra 6 linhas com `A ` (conferir a ordem alfabética e a mensagem de `git init` sobre branch padrão, que pode ser `master` ou `main` conforme a configuração; o capítulo manda enviar `main`).
19. 9.8: `pip install gradio==6.34.0; python app_gradio.py` imprime `* Running on local URL:  http://127.0.0.1:7860` (conferir os espaços exatos).

#### Com chave [chave]

20. 9.2 (US$ 0,003 e US$ 0,05): `python rodar_eval.py --modelo haiku` e `--modelo sonnet`, depois `python comparar_resultados.py resultados_haiku.jsonl resultados_sonnet.jsonl`. Conferir as linhas de resumo, a contagem de discordâncias e o valor-p.
21. 9.2 (US$ 0,002): `python juiz_posicao.py --modelo haiku` imprime 5 linhas de pares e a consistência.
22. 9.3 (centavos): `python chamada_com_log.py` e depois `python resumir_log.py` e `Get-Content log_chamadas.jsonl -TotalCount 1` mostram uma linha JSON com `tokens_in`, `custo_usd`, `latencia_ms` e `parada` e **sem** o texto do prompt.
23. 9.4 (US$ 0,001): `python resumidor_injecao.py release_normal.txt`, `release_injecao_visivel.txt` e `release_injecao_oculta.html` mostram, para a versão ingênua e a defendida, se `ALFA-7731` apareceu. Os resultados variam entre execuções: registrar o que ocorreu e atualizar o texto do capítulo se o padrão for diferente do descrito.
24. 9.5 (US$ 0,0003): `python triagem_injecao.py email_cliente.txt` classifica como injeção; `python triagem_injecao.py release_normal.txt` como normal.
25. 9.6 (US$ 0,00006): `python resumir_anonimo.py` envia só o texto anonimizado e restaura os dados no resumo.
26. 9.8 (US$ 0,0002): no `streamlit run app_copom.py`, colar `ata_exemplo.txt` e clicar em Resumir: aparecem as quatro seções, o custo (`US$ 0.0002`) e "Resumos restantes nesta sessão: 4"; após 5 usos o botão fica desabilitado. Conferir também que a chave da variável de ambiente é lida (se o terminal foi aberto antes de criar a variável, aparece a mensagem de erro do capítulo).
27. 9.8 (publicação): conferir no Streamlit Community Cloud os nomes dos botões e campos citados (**Create app**, **Yup, I have an app**, **Advanced settings**, **Secrets**, **App URL**), a lista de versões de Python (o capítulo diz que a padrão é a 3.12 e que o app roda em qualquer versão recente; testar se o 3.14 aparece) e se o segredo `ANTHROPIC_API_KEY = "..."` vira variável de ambiente lida por `os.environ`.
28. 9.8 (Hugging Face): conferir, com uma conta gratuita, se a opção Gradio ao criar o Space pede mesmo um plano pago (a documentação diz que sim, em 18/12/2026), e, se o aluno tiver o PRO, o fluxo completo com `README.md` de cabeçalho, `requirements.txt` com `anthropic==2.22.0` e o Secret.

### Testes no Windows: módulo 10

Todo código Python do módulo foi executado em Linux, Python 3.14.6, com `numpy 2.5.5`, `pandas 3.1.2`, `matplotlib 3.11.2`, `ruff 0.17.8` e (para os trechos opcionais) `anthropic 2.23.0` e `mcp 2.3.0`. Nenhum teste usou chave de API ou rede além do PyPI. O revisor precisa conferir, no Windows 11 (PowerShell 5.1 e PowerShell 7), os itens abaixo. Os caminhos nas saídas do texto usam `C:\Users\gusta\...`.

Preparação: `py -3.14 -m venv ~\cursos\venv-m10`, `~\cursos\venv-m10\Scripts\Activate.ps1`, `pip install -r exercicios\m10\10.9\requirements.txt`.

#### Comandos de sistema (saída que depende do Windows)

1. `py -0p` e `py -3.14 --version` (10.1): esperado ` -V:3.14 *        C:\Users\gusta\AppData\Local\Programs\Python\Python314\python.exe` e `Python 3.14.x`. Conferir o formato exato da linha do `-0p` (a linha com `*` é a do Python padrão) e se o Anaconda aparece (não deveria).
2. `py -3.14 -m venv ~\cursos\venv-m10` seguido de `~\cursos\venv-m10\Scripts\Activate.ps1` (10.1): o prompt ganha `(venv-m10)`. Conferir que `~` é expandido pelo `py`/`venv` no PowerShell 5.1 (o `~` é expandido pelo PowerShell em argumentos de cmdlets, mas pode **não** ser expandido ao chamar um executável externo como `py`; se falhar, trocar por `$HOME\cursos\venv-m10` no texto).
3. `python versao.py` (10.1): `Versão: 3.14.x` e `Programa: C:\Users\gusta\cursos\venv-m10\Scripts\python.exe`.
4. REPL (10.1): `python`, digitar as linhas do capítulo e `exit()`. Conferir o traceback do `NameError` (o 3.14 pode colorir).
5. VS Code (10.1): `code juro_real.py`; células do `celulas.py` com **Run Cell**; pedido de instalação do `ipykernel`; `Ctrl+Shift+P` com **Create: New Jupyter Notebook**; **Select Kernel** mostrando o `venv-m10`. Conferir os nomes dos menus em português ou inglês.
6. `Invoke-Item selic_ipca.png` (10.14): abre o PNG no visualizador padrão.

#### Scripts do módulo (comparar a saída do capítulo)

7. `python juro_real.py` (10.1): `Juro real (Fisher): 9.16`.
8. `python tipos.py` (10.2), `python textos.py` (10.3), `python colecoes.py` (10.4), `python fluxo.py` (10.5), `python funcoes.py` (10.6): comparar com as saídas do texto. Atenção a `0.30000000000000004` e `1126.83`.
9. `python erros.py` (10.7): o traceback final deve mostrar `ZeroDivisionError: division by zero` (os caminhos e os `^^^` mudam). Os tempos de espera impressos (`0.02s`, `0.04s`) devem bater.
10. `python arquivos.py` (10.8): criar a pasta `saida\`; abrir `saida\ipca.csv` no **Excel em português**: duas colunas separadas, `0,42` como número com vírgula, acentos corretos (`utf-8-sig`). Confirmar que não aparecem linhas em branco entre as linhas (`newline=""`).
11. `python calculos.py` e `python usar_calculos.py` (10.9): saídas do texto.
12. `python -c "import pandas_inexistente"` (10.9): última linha `ModuleNotFoundError: No module named 'pandas_inexistente'`.
13. `winget install --id=astral-sh.uv -e` e `uv --version` (10.9): esperado `uv 0.14.0` ou mais novo. Conferir se o `winget` pede `--accept-source-agreements`, e se é preciso abrir um terminal novo.
14. `uv init analise-selic --python 3.14`, `uv add pandas`, `uv run main.py` (10.9): comparar com o bloco do texto. A saída do texto veio do uv 0.11.32 no Linux (o uv 0.14.0 só foi confirmado pelo PyPI); a primeira linha no Windows deve citar o caminho com `\`. Conferir a linha `Using CPython 3.14.x`, o `.git` criado pelo `uv init` (depende de o Git estar instalado) e `uv tree`.
15. `uv add --dev ruff`, `uv tree`, `uv run --with matplotlib python -c "import matplotlib; print(matplotlib.__version__)"` (esperado `3.11.2`), `Remove-Item -Recurse -Force .venv`, `uv sync` (10.9).
16. `pip install -r requirements.txt` e `pip freeze` no `venv-m10` (10.9): wheels do Windows de `numpy`, `pandas`, `matplotlib` para o Python 3.14.
17. `python classes.py` (10.10), `python tipos_dicas.py` (10.11): saídas do texto.
18. `pip install ruff==0.17.8`, `ruff check sujo.py --output-format concise`, `ruff check --fix limpo.py --output-format concise`, `ruff format limpo.py` (10.11): conferir que no Windows o `ruff` detecta o `pyproject.toml` da pasta e que o `ruff format` mantém as quebras de linha. Atenção: o `ruff format` pode converter as quebras de linha CRLF; conferir se o `git diff` não acusa mudança em todas as linhas.
19. `pip install mypy` e `mypy tipos_erro.py` (10.11): a mensagem esperada está no texto; a versão do mypy não foi fixada.
20. `python numpy_basico.py` (10.12): comparar com o texto. Os tempos do laço e do NumPy variam; só a linha `mesmo resultado: True | laço mais lento que NumPy: True` precisa bater.
21. `python mqo.py` (10.12): conferir os coeficientes `[0.6602 0.1101 0.0189]`, `R2: 0.6483`. **Atenção:** a linha `LinAlgError: Singular matrix` depende de arredondamento de ponto flutuante; no Windows pode aparecer `inv não reclamou (mas o resultado seria lixo numérico)`. Se acontecer, ajustar o texto.
22. `python bcb_ibge.py` (10.13): comparar toda a saída com o capítulo (tabelas do pandas, `datetime64[us]`, `Freq: MS`). Conferir que o `juro_real.csv` é gerado em UTF-8.
23. `python pandas3.py` (10.13): o aviso `ChainedAssignmentError` tem o caminho do arquivo no Windows; conferir o texto completo do aviso e que as linhas `str`, `[38.0, 62.0]`, `[38.0, 0.0]` e `datetime64[us]` batem. Se o `pyarrow` estiver instalado, o `dtype` continua mostrando `str`.
24. **Rede (não testado, hosts bloqueados no ambiente de escrita):** `python baixar_dados.py` (10.13). Conferir: (a) as séries 432 e 433 respondem com `data` `dd/mm/aaaa` e `valor` em texto; (b) a consulta diária de 01/01/2024 até hoje (menos de 10 anos) não dá HTTP 400; (c) a URL do IBGE com `N1[all]` funciona no `urllib.request` (os colchetes não são codificados; se der erro de URL, trocar por `N1%5Ball%5D`); (d) a estrutura do JSON do IBGE é exatamente `[0]["resultados"][0]["series"][0]["serie"]` com chaves `AAAAMM`; (e) `python bcb_ibge.py --real` roda sobre `dados_reais\` (a Selic real pode ter índices e quantidade de pontos diferentes; a fórmula do juro real continua válida). Conferir ainda se o IBGE devolve o IPCA mensal igual ao da série 433 do BC (a amostra didática assume que sim, a comparação do script imprime `True` ou `False`).
25. `python grafico_selic_ipca.py` (10.14): imprime `datetime64[us] (18, 4)` e `gráfico salvo em selic_ipca.png`. Abrir o PNG: dois painéis, azul e laranja. Testar também a variante com janela (remover o `Agg` e usar `plt.show()`), e acentos na fonte padrão.
26. `python async_basico.py` (10.15): os tempos (`1.5s`, `0.5s`, `0.3s`) podem variar um décimo; no Windows, o resolução do relógio de `time.sleep` costuma ser de ~15 ms, o que não deve mudar os tempos arredondados.
27. `python classificar_paralelo.py --simulado` (10.15): `12 chamadas em 0.9s, custo US$ 0.000132`.
28. **Com chave e custo (~US$ 0,00015):** `python classificar_paralelo.py` (10.15) com `ANTHROPIC_API_KEY` definida e `pip install anthropic`. Conferir: o parâmetro `thinking={"type": "disabled"}` é aceito pelo Haiku 5.5 (documentado no 6.4); as 12 respostas são uma palavra (ALTA, BAIXA ou NEUTRA); `usage.input_tokens` por chamada em torno de 100 e `output_tokens` de 1 a 5; custo total na ordem de US$ 0,0001 a 0,0002; sem `RateLimitError` com `SIMULTANEAS = 4`.
29. `pip install mcp` e `python testar_servidor_async.py` (10.15): `PETR4: R$ 38,42 (simulado)` e `42`. Conferir no Windows que `from mcp import Client` e `from mcp.server.mcpserver import MCPServer` funcionam no `mcp` 2.3.0.

#### Exercícios (verificadores)

30. Em cada pasta `exercicios\m10\10.N` (N de 2 a 8, 10 a 15), `python testar.py` com o arquivo inicial deve mostrar `[falta]` ou `[erro]` e sair com código 1; com a solução de `solucoes.md` colada em `exercicios.py`, todos `[ok]`. Em Linux todos os 13 verificadores passaram com as soluções e falharam com os iniciais.
31. `10.8\testar.py` usa `tempfile`; confirmar que cria e apaga pastas temporárias sem `PermissionError` no Windows (o Defender às vezes segura arquivos recém-criados).
32. `10.14\testar.py` grava PNGs em pasta temporária com o backend `Agg`: confirmar que não abre janela.
33. `10.15\testar.py`: o teste de `rodar_limitado` exige duração entre 0,28 e 0,5 s; no Windows, os temporizadores do `asyncio` têm resolução de ~15 ms. Se o teste ficar instável, relaxar os limites.
34. Limpar `__pycache__` antes de comitar.

### Testes no Windows: módulo 11

Tudo foi testado em Linux com Python 3.14.6, scikit-learn 1.10.0, XGBoost 3.4.1, LightGBM 4.7.0, NumPy 2.5.5, pandas 3.1.2, matplotlib 3.11.2, SciPy 1.18.1 e statsmodels 0.15.0. A saída dos scripts é determinística pelas sementes, mas **pode variar na 3ª casa decimal** (ou no número exato de rodadas do early stopping) entre sistemas, por causa de paralelismo e de bibliotecas numéricas. Sempre conferir o padrão, e não o último dígito. Todos os comandos abaixo assumem PowerShell 5.1 ou 7, na pasta `C:\Users\gusta\cursos\ml`, com o `.venv` ativo.

#### Wheels para Python 3.14 no Windows (conferido no PyPI em 18/12/2026)

| Pacote | Versão | Wheel Windows x64 encontrado |
| --- | --- | --- |
| scikit-learn | 1.10.0 | `cp314-cp314-win_amd64` |
| xgboost | 3.4.1 | `py3-none-win_amd64` (também `win_arm64`) |
| lightgbm | 4.7.0 | `py3-none-win_amd64` |
| numpy / pandas / matplotlib | 2.5.5 / 3.1.2 / 3.11.2 | `cp314-cp314-win_amd64` |
| scipy / statsmodels | 1.18.1 / 0.15.0 | `cp314-cp314-win_amd64` |
| joblib / xlrd | 1.6.0 / 2.0.2 | `py3-none-any` / `py2.py3-none-any` |

Se algum `pip install` tentar compilar (mensagem pedindo "Microsoft Visual C++ 14.0 or greater is required"), a causa é uma versão sem wheel para o Python em uso: rode `py -3.14 --version` e `python --version`, confirme que o `.venv` usa o 3.14 e, em último caso, crie o ambiente com `py -3.13 -m venv .venv` (todas as bibliotecas acima têm wheels para o 3.13).

#### Lista de conferência

1. `cd ~\cursos; mkdir ml; cd ml; py -3.14 -m venv .venv; .\.venv\Scripts\Activate.ps1` → prompt com `(.venv)`. (11.1)
2. `python -m pip install scikit-learn==1.10.0 statsmodels pandas numpy matplotlib scipy xgboost==3.4.1 lightgbm==4.7.0 joblib xlrd` → termina com `Successfully installed ...`. Conferir que não compilou nada e quanto tempo levou. (11.1)
3. `python -c "import sklearn, xgboost, lightgbm; print(sklearn.__version__, xgboost.__version__, lightgbm.__version__)"` → `1.10.0 3.4.1 4.7.0`. **Conferir se o `pip` não instalou o XGBoost 3.4.2 por engano** (o site de documentação já mostrava a 3.4.2 em 18/12/2026; o PyPI listava a 3.4.1 e o pin `==3.4.1` a garante). (11.1)
4. `python ols_vs_ml.py` → 5 linhas, a primeira `Coef. educ: 0.1065 EP: 0.0134`. (11.1)
5. `python ols_closed.py` → `beta = [-1.6   0.45]`, as três iterações (`w = 0.6037`, `0.8452`, `0.9418`), e no fim `lr=1.2 iter 5 [ -6.68 -15.11   3.8 ]`. Conferir também o trecho `sklearn: [ 1.0247  2.0127 -1.0134]` acrescentado no passo 4 do capítulo. (11.2)
6. `python vies_variancia.py` → `grau escolhido na validação: 5`, `EQM no teste (aberto uma vez): 0.0834`, e a tabela viés²/variância do grau 1, 3 e 9. (11.3)
7. `python ridge_lasso.py` → `lambda =  0: beta = [-1.2441  1.1356]`, EQM de teste MQO 1.464, Ridge 1.423, Lasso 0.904 e `coeficientes não nulos do Lasso: 9 de 40`. Verificar se aparece `ConvergenceWarning` (no Linux não apareceu). (11.4)
8. `python cv.py` → ao final, `RMSE com TimeSeriesSplit   : 0.514   por dobra: [0.824 0.733 0.531 0.259 0.221]` e `Tendência, RMSE KFold embaralhado: 2.29 | TimeSeriesSplit: 11.84`. (11.5)
9. `python logit.py` → `Newton 6: b = [-4.488   1.2823]` e `sklearn alpha=0  : [-0.279 -0.346  0.686  0.512]`. **Confirmar que `LogisticRegression(alpha=0)` é aceito na 1.10.0 do Windows** (o parâmetro `alpha` é novo; `C` ficou obsoleto) e que o `statsmodels` não emite avisos de convergência. (11.6)
10. `python metricas.py` → `acurácia=0.930 precisão=0.667 recall=0.600 F1=0.632` e a tabela de limiares (custo mínimo 3028 em 0.10). (11.7)
11. `python arvore.py` → `Gini raiz: 0.48 | entropia raiz: 0.971` e `max_depth=None folhas= 393 AUC treino=1.000 AUC teste=0.593`. (11.8)
12. `python floresta.py` → `AUC teste: árvore=0.636 logit=0.789 floresta=0.794`; a importância por permutação do `ruido` deve ficar perto de 0.008. (11.9)
13. `python boosting.py` → as 3 rodadas à mão (EQM 1.8087, 0.5287, 0.2088) e `sklearn (3 stumps): [3.725 3.725 5.85  7.85  7.85 ]`. Em `XGBoost :` e `LightGBM:` as rodadas e a AUC podem diferir um pouco (padrão: dezenas de rodadas, AUC de teste perto de 0.82). Verificar se o `LightGBM` emite avisos (`verbose=-1` deve silenciar) e se `early_stopping_rounds` no construtor do `XGBClassifier` é aceito. (11.10)
14. `python pipeline.py` → `AUC por dobra: [0.747 0.644 0.763 0.721 0.729]`, `melhor alpha: {'modelo__alpha': 100}` e `ruído puro, AUC com vazamento: 0.834 | com pipeline: 0.499`. Conferir que o arquivo `modelo_credito.joblib` foi criado. (11.11)
15. `python nao_sup.py` → `iter 1: ... inércia=80.600`, `iter 2: ... inércia=2.000`, `autovalores: [9.3394 0.1606]` e `acumulada 3 PCs: 0.995`. Os sinais de PC1/PC2/PC3 podem vir invertidos. (11.12)
16. `python solucao_11_3.py` (na pasta do 11.3) → cria `vies_variancia.png`; conferir que o gráfico abre e `matplotlib.use("Agg")` não gera erro. (exercício 11.3)
17. Cada `solucao_11_X.py` roda sem erro, e as saídas batem com `exercicios/m11/solucoes.md`. Atenção ao 11.2, exercício 2: para `lr=1.1` o valor de `w` é um número gigantesco (`-1.5e+79`); no Windows deve ser igual.
18. **Teste mais importante: dados reais do 11.13.** Em `projeto_credito`, rodar `python -c "from dados_credito import carregar; d, o = carregar(); print(o, d.shape, d['default'].mean().round(4)); print(d.columns.tolist()[:6]); print(d['EDUCATION'].value_counts().sort_index())"`. Esperado: `UCI (dados reais) (30000, 24)`, taxa de inadimplência perto de `0.2212` (valor lembrado da literatura, **não confirmado**), colunas `['LIMIT_BAL', 'SEX', 'EDUCATION', 'MARRIAGE', 'AGE', 'PAY_0']`. Conferir: (a) o download direto (`urlretrieve`) funciona e o zip contém `default of credit card clients.xls`; (b) `pd.read_excel(..., header=1)` precisa do `xlrd` e lê 30.000 linhas; (c) a coluna `ID` é a primeira (descartada por `iloc[:, 1:]`) e há exatamente 24 colunas depois disso; (d) os valores de `EDUCATION` (0, 5 e 6 aparecem?) e `MARRIAGE` (0 aparece?). Se falhar, usar o plano B do capítulo (baixar pelo navegador e salvar em `dados\uci_credito.zip`).
19. `python projeto_credito.py` com a base **real**: anotar AUC de CV e de teste de cada modelo, o IC da diferença XGBoost menos logit e a tabela de calibração. Os textos do capítulo (11.13) e das soluções descrevem a base sintética e dizem que o resultado real será diferente; **ajustar a redação se, na base real, o XGBoost vencer claramente o logit** (o texto atual diz que o intervalo contém zero, o que vale só para a sintética). Tempo esperado: 1 a 3 minutos.
20. `python solucao_11_13.py` → mesma checagem do 11.13, com a base real: os limiares escolhidos para `c_FN` = 3, 5, 10 devem ficar perto de 0,25, 0,17 e 0,09 se o modelo estiver calibrado.
21. Windows PowerShell 5.1: acentos nas saídas (`±`, `²`, `σ`) no terminal. Se aparecerem como `?` ou caracteres estranhos, rodar `chcp 65001` ou `[Console]::OutputEncoding = [System.Text.Encoding]::UTF8` antes. Os scripts não gravam arquivos de texto com acento; `print` pode precisar dessa configuração em consoles antigos.
22. `Get-Command python` dentro do `.venv` aponta para `...\ml\.venv\Scripts\python.exe`, e fora dele pode apontar para o Anaconda ou para o atalho da Microsoft Store (capítulo 1.4).

### Testes no Windows: módulo 12

Todos os comandos abaixo foram executados em Linux (Python 3.14, PyTorch 2.16.0 em CPU, NumPy 2.5.5). O que **precisa** ser conferido no Windows 11 (PowerShell 5.1 e PowerShell 7) está marcado com [CONFERIR]. Pasta de trabalho: `C:\Users\gusta\cursos\deep-learning`. As saídas numéricas esperadas são as da apostila; diferenças só na última casa decimal são aceitáveis (exceto onde dito).

1. **Ambiente (12.1).** `mkdir ~\cursos\deep-learning`, `cd`, `py -3.14 -m venv .venv`, `.\.venv\Scripts\Activate.ps1`, `pip install numpy`. Esperado: `Successfully installed numpy-2.5.5` (ou mais novo). [CONFERIR] o prompt `(.venv)`.
2. **`Copy-Item ~\cursos\curso-ia\exercicios\m12\12.1\*.py .`** copia `ativacoes.py` e `neuronio.py`. [CONFERIR] que o `*.py` com `.` final funciona no PS 5.1 e no 7.
3. **`python neuronio.py`** deve imprimir `z = 0.50` e `sigmoid(z) = 0.6225  (probabilidade de inadimplencia)`.
4. **`python ativacoes.py`**: 16 linhas, a última `gelu     erro maximo da derivada: 1.41e-11` (a ReLU mostra erro 5.00e-01; os expoentes das outras podem variar um pouco no Windows, ficando todos abaixo de 1e-9).
5. **`python forward.py`** (12.2): `Z1`, `A1`, `Z2` e `A2 = [[0.9241] [0.9707]]`, `parametros de 784-128-10: 101770` e os dois `softmax` com `[0.659  0.2424 0.0986]`.
6. **`python gradiente.py`** (12.3): `passo 1: w=1.5333 b=0.6667 perda=0.2163`, `apos 500 passos: w=1.5000 b=0.3333`, `lr=0.3 perda final = 6.00928e+15` (em ponto flutuante o expoente pode diferir um pouco), `w estimado: [ 2.47 -1.24] b: 0.48`.
7. **`python grafo_a_mao.py`** (12.4): `a=6.0  z=5.0  h=5.0  L=4.0` e `dL/dw = 8.0   dL/db = 4.0   dL/dx = 12.0`.
8. **`python treino_xor.py`**: `parametros: 17`, perdas 0.3350, 0.1666, 0.0990, 0.0398, 0.0109 (usa `random.seed(42)`; o gerador do Python é igual em todos os sistemas, então os números devem coincidir exatamente).
9. **Instalar o PyTorch (12.5):** `pip install torch --index-url https://download.pytorch.org/whl/cpu`. [CONFERIR] (a) que este é mesmo o comando que o seletor de pytorch.org mostra para Stable, Windows, Pip, Python, CPU na data da conferência (a leitura por WebFetch trouxe uma cópia antiga da página, que mostrava a versão 2.7.0 e não o comando); (b) que existe roda para Python 3.14 no Windows na versão 2.16.0; (c) o tamanho do download (a apostila diz "cerca de 200 MB").
10. **`python -c "import torch; print(torch.__version__, torch.cuda.is_available())"`**: a apostila diz `2.16.0+cpu False`. [CONFERIR] a string exata da versão.
11. **`python tensores.py`** (12.5): a primeira linha no Linux é `torch 2.16.0+cu132`; no Windows com a roda de CPU deve ser `torch 2.16.0+cpu`. O resto deve coincidir (inclusive `L = 4.0 | dL/dw = 8.0 | dL/db = 4.0` e `sem zerar, dL/dw = 16.0`).
12. **`python treino_mlp.py`** (12.6): acurácia de teste da reta cerca de 0.884 e da rede cerca de 0.976 (números do PyTorch aleatório podem mudar na terceira casa em outra plataforma); `parametros: 1185`; `acuracia da copia carregada` igual à da rede. Tempo no Linux: 27,5 s em máquina ocupada. [CONFERIR] que cria `mlp.pt` e que `Remove-Item mlp.pt` o apaga.
13. **`python machado_dados.py`** (12.7): baixa o `.zip` (6 MB) de raw.githubusercontent.com e imprime `3,058,570 caracteres, 118 simbolos distintos`. [CONFERIR] (a) o download atrás de antivírus ou proxy; (b) a primeira linha impressa, `ROMANCE, Ressurreição,1872`, com acentos corretos no PowerShell 5.1; se aparecerem símbolos estranhos, `$env:PYTHONUTF8 = "1"` deve resolver; (c) que `dados\machado_romances.txt` é gravado em UTF-8.
14. **`python bigramas.py`** (12.7): `vocabulario V = 89`, `[contagem] perda treino 2.3514 | valid 2.3429` e `[gradiente] perda treino 2.3604 | valid 2.3496`. O texto gerado pode diferir no Windows (o gerador aleatório do PyTorch depende da plataforma).
15. **`python embeddings_char.py`** (12.8): `parametros: 30979`, perda de validação final entre 1,8 e 2,0, `cosseno medio vogal-vogal` bem maior que `vogal-consoante`.
16. **`python self_attention.py`** (12.9): as matrizes do começo são determinísticas e devem coincidir exatamente (`0.4011, 0.1978, 0.4011` etc.); as medições com números aleatórios (2.02, 8.14, 22.59) podem diferir um pouco.
17. **`python bloco_transformer.py`** (12.10): `True`, `True`, `real = 49,984 | formula 12d^2 + 13d = 49,984` e `GPT-2 small       :   124,439,808 parametros`.
18. **`python bpe.py`** (12.11): as 6 fusões do exemplo de brinquedo, e `500 fusoes | vocabulario  756 | 163,195 tokens | 2.52 bytes por token`. [CONFERIR] o tempo (alguns segundos) e os acentos na frase `infância`.
19. **`python mini_gpt.py --preset cpu-rapido`** (12.12): `parametros: 832,512 (0.83 M)`, perda inicial perto de 4.53, final perto de 1.60 (treino) e 1.64 (validação). Tempo no Linux, com 2 threads e máquina compartilhada: 371,5 s. [CONFERIR] (a) o tempo no notebook do aluno, para ajustar a frase "de uns 3 a uns 15 minutos"; (b) a mensagem de `dispositivo: cpu | threads: N`; (c) se `--threads 2` melhora o tempo; (d) a amostra com acentos no console; (e) que o checkpoint `dados\gpt.pt` é criado.
20. **`python mini_gpt.py --carregar dados\gpt.pt --gerar "Capitu" --tamanho 400 --temperatura 0.7`**: imprime `parametros: 832,512 (0.83 M)` e uma amostra começando por `Capitu`. [CONFERIR] que o `torch.load` do arquivo funciona (usa `weights_only=True`, o padrão atual).
21. **`python mini_gpt.py --preset cpu-notebook`**: `parametros: 1,838,592 (1.84 M)`. Medido no Linux: cerca de 0,75 s por passo (60 passos), logo cerca de 25 minutos para 2.000 passos. [CONFERIR] o tempo no Windows.
22. **Google Colab (12.12, passo 5).** [CONFERIR] os nomes dos menus em português ("Ambiente de execução > Alterar o tipo de ambiente de execução") e da GPU oferecida; que `!python mini_gpt.py --preset colab` roda até o fim e imprime `parametros: 10,814,208 (10.81 M)`; o tempo de treino na GPU grátis; que o download de `dados/gpt.pt` funciona pelo painel de arquivos. Esta parte não foi testada (o Colab não é acessível do ambiente de escrita).
23. **`python calculo_escala.py`** (12.13): primeira tabela com `Llama 3 405B      4.05e+11  1.56e+13          38.5         3.79e+25`; `26,617,796 horas-GPU`; `perda prevista = 1.819` para o Llama 3 405B; `queda de 16.1%`.
24. **Soluções (`solucoes.md`).** Cada trecho de código é um programa que roda sozinho nas condições descritas. [CONFERIR] o 12.6 (exercício 3) com `pip install scikit-learn`, e o 12.7 (exercícios 2 e 3), que leva alguns minutos.
25. **Limpeza.** [CONFERIR] `Remove-Item -Recurse dados` e `Remove-Item mlp.pt` funcionam e que `.gitignore` do projeto 9 ignora `dados/` e `*.pt`.

### Testes no Windows: módulo 13

Todos os scripts foram testados em Linux com Python 3.14 (uv, `/home/user/venvs/m13`), PyTorch 2.16.0, transformers 5.27.1, peft 0.22.0, trl 1.20.0, datasets 5.2.0, anthropic 2.22.0, openai 3.74.0, pymupdf 2.3. Sem chave de API e sem baixar pesos do Hugging Face (host bloqueado aqui). Abaixo, o que precisa ser conferido no Windows (PowerShell 5.1 e 7), com a saída escrita na apostila.

#### A. Roda só com Python (conferir a saída)

1. `cd ~\cursos\curso-ia\exercicios\m13\13.1; python custos_prompt_rag_ft.py`. Saída: A 61.60, B 7.60, C 3.60, "C custa 5.8% de A", economia 0.000140, equilibrio 178,571.
2. `cd ...\13.2; pip install numpy; python lora_matematica.py`. Saída no capítulo 13.2. Conferir: os erros relativos do posto (0.822, 0.624, 0.027, 0.024) e o erro médio 4 bits (0.001865) usam números aleatórios com semente fixa; no Windows podem diferir na 3ª casa (numpy gera os mesmos números com `default_rng(0)` em qualquer SO, deve bater).
3. `cd ...\13.3; pip install torch numpy; python lora_na_mao.py`. Saída: perdas 0.0000 / 0.2402 / 0.0012, `512 de 5825 (8.8%)`, `OK`, `True`. Os valores de perda podem diferir ligeiramente (versão do PyTorch).
4. `cd ...\13.3; pip install peft trl datasets tokenizers transformers; python dados_copom.py; python teste_local_peft.py`. Saída: 60 e 9 exemplos; `trainable params: 34,816 || all params: 168,256 || trainable%: 20.6923`; lista de arquivos salvos; `merge_and_unload preserva as saidas: True`; `OK`. Conferir no Windows: aviso sobre symlinks do Hugging Face não deve aparecer (nenhum download); se aparecer erro de `use_cpu`, reportar.
5. `cd ...\13.4; python memoria_gguf.py`. Saída no capítulo 13.4.
6. `cd ...\13.4; python servidor_falso.py` (numa janela) e `python chat_local.py "oi"` (noutra). Saída: `(resposta falsa) oi`. Depois `pip install openai; python chat_compat_openai.py http://localhost:11434/v1 qwen3.5:4b oi`. Saída: `(resposta falsa v1)`. O servidor falso ocupa a porta 11434: feche-o antes de rodar o Ollama de verdade.
7. `cd ...\13.5; pip install pillow pymupdf anthropic; python custo_imagem.py` (sem argumentos). Saída no capítulo 13.5. Com um PDF qualquer: `python triagem_pdf.py arquivo.pdf 2 3` (conferir que cria `arquivo_recorte.pdf` com 2 páginas). `python teste_local.py` cria `tabela.png` e `release.pdf` e imprime os blocos; apagar os dois arquivos depois.
8. `cd ...\13.6; python custo_voz.py; python teste_srt.py`. Saídas no capítulo 13.6.
9. `cd ...\13.7; pip install torch; python dpo_loss.py`. Saída no capítulo 13.7. `pip install trl peft datasets tokenizers transformers; python dpo_trl_teste.py`. Esperado: termina com `OK: DPOTrainer rodou` (os números do log variam).
10. `cd ...\13.8; python votacao.py` (usa só `random` e `collections`; a sequência de números aleatórios do Python é igual em todos os sistemas, então a saída deve bater exatamente). `python efeito_esforco.py --simulado` (precisa de nada; só o módulo `sys`).
11. `cd ...\13.9; pip install torch; python autoencoder_esparso.py` (10 a 20 s). A saída depende de aleatoriedade do PyTorch (semente 0) e pode diferir entre CPU Windows e Linux: conferir só o padrão (L1=0 com muitas unidades ativas, L1=0,05 com poucas).
12. `cd ...\13.10; pip install torch; python contar_parametros.py`. Saída no capítulo 13.10.

#### B. Precisa de rede, GPU ou chave (não rodado aqui)

13. **Colab (13.3, partes 3 a 7).** Conferir: nomes dos menus em português (Ambiente de execução, Alterar tipo de ambiente de execução, GPU/T4); que `!pip install -q peft trl datasets` funciona com as versões do Colab no dia; que `python finetune_colab.py antes` imprime `acerto exato no teste: X/9`; que `python finetune_colab.py` treina sem erro (fp16 com modelo em float32), imprime `trainable params` e `acerto exato`; que o adaptador é salvo em `qwen3-0.6b-copom-lora`; que a célula do `drive.mount` e do `PeftModel` funciona. **O valor do acerto antes e depois nunca foi medido**: anotar e, se muito diferente do esperado (perto de 9/9 depois), ajustar o texto e `epocas`. Conferir também o número de parâmetros treináveis real do Qwen3-0.6B com `all-linear` r=16 e se `enable_thinking` é aceito em `apply_chat_template` com a versão atual (a página do modelo confirma o parâmetro).
14. **Ollama (13.4).** `ollama --version` (frase exata), `ollama run qwen3.5:4b` (as linhas `pulling manifest ... success` e `>>> Send a message (/? for help)`), `ollama list` (cabeçalho `NAME ID SIZE MODIFIED`), `ollama ps`, `ollama rm`, `ollama run MODELO --verbose`. Conferir também a mensagem de erro do PowerShell em pt-BR para `ollama` não reconhecido e o erro `[WinError 10061]` de `chat_local.py` com o Ollama fechado. Rodar `python chat_local.py "Explique a taxa Selic em duas frases."` e `python chat_compat_openai.py http://localhost:11434/v1 qwen3.5:4b "..."` com o modelo real. Conferir se os tamanhos da tabela (qwen3.5 e gemma4) ainda são os da biblioteca.
15. **LM Studio (13.4).** Conferir o nome das abas (a descrição do servidor local "aba de desenvolvedor" é aproximada), a porta 1234 e o identificador do modelo. Conferir termos de uso e licença na página (não verificado pelo autor).
16. **Whisper local (13.6).** `pip install faster-whisper; python transcrever_local.py leitura.m4a small`. Conferir: o `.m4a` do gravador do Windows abre (precisa do FFmpeg embutido do `faster-whisper`/PyAV; reportar se der erro), a saída `idioma: pt, duração: N s` e os arquivos `.txt` e `.srt`. Se o `.m4a` falhar, tentar `.mp3` ou `.wav`.
17. **API da Anthropic (13.5 e 13.8, com chave).** `python ler_documento.py release_recorte.pdf "..."`: conferir que o PDF é aceito, que o JSON volta e que a última linha mostra tokens e custo. `python efeito_esforco.py`: conferir que `thinking={"type": "adaptive"}` com `output_config={"effort": ...}` é aceito pelo `anthropic` 2.22.0 em `claude-haiku-5-5` e que `usage.output_tokens_details.thinking_tokens` existe (o código usa `getattr`). Testar também `thinking={"type": "disabled"}` (exercício 13.8, passo 4). Exemplo de Files API do 13.5 (passo 4): conferir `client.files.upload` e o bloco `{"type": "file", "file_id": ...}` em `document`.
18. **PDFs reais (13.5).** `python triagem_pdf.py` num release real de empresa da B3 (conferir contagem de páginas com texto).
19. **Leitura do artigo (13.10).** Conferir que o PDF `1706.03762.pdf` baixado de arxiv.org é aceito por `ler_documento.py` (cerca de 15 páginas) e o custo (cerca de US$ 0,007).

### Testes no Windows: módulo 14

Os scripts foram rodados em Linux (Python 3.14, só biblioteca padrão; `classifica_tom.py` no modo `--simular`). O que precisa ser conferido no Windows 11 (PowerShell 5.1 e 7) está marcado [CONFERIR]. Pasta de trabalho: `C:\Users\gusta\cursos\curso-ia\exercicios\m14`.

1. **`cd ~\cursos\curso-ia\exercicios\m14\14.1` e `py tendencias.py`** deve imprimir exatamente: `Preco apos 1 ano (13x/ano): US$ 0.0769`, `Preco apos 2 anos: US$ 0.0059`, `Queda por trimestre: 47.3%`, `Fator anual do horizonte (doubling 3.6 meses): 10.1x`, `Horizonte em 12 meses se linear em log: 272.1 h`, `Meses ate 200 h a partir de 27 h: 10.4`. [CONFERIR] os acentos não aparecem porque as frases são sem acento.
2. **`py verifica_fontes.py fontes.csv`** (14.2): uma linha por fonte, `OK  200 Nome` ou `VER código Nome`, e `7 fontes, N para conferir`. [CONFERIR] que as 7 respondem 200 (algumas podem dar 403 a scripts); [CONFERIR] que o CSV salvo pelo Excel como "CSV UTF-8" lê sem erro. Testado em Linux só contra servidor local (200 e 404).
3. **`py classifica_tom.py --simular`** (14.3): 8 linhas `ok` e `acerto: 8/8 = 100%`, `tokens: 960 entrada, 40 saida; custo US$ 0.000116`.
4. **`py classifica_tom.py trechos.csv`** (14.3, com chave): [CONFERIR] com `ANTHROPIC_API_KEY` configurada e `pip install anthropic`. Não testado (sem chave). Esperado: uma linha por trecho, `acerto: N/8` e custo abaixo de US$ 0,01. [CONFERIR] que `resposta.usage.input_tokens` e `output_tokens` existem e que `max_tokens=2048` basta com o raciocínio adaptativo do Haiku 5.5.
5. **`py pontua_portfolio.py portfolio_notas.csv`** (14.4): as 9 linhas do capítulo, de `1. 06-rag-atas-copom 11/12 FIXAR` a `9. 07-multiagente-investimento 7/12 -----`.
6. **`gh repo list --limit 20 --json name,description,pushedAt,url`** (14.4): [CONFERIR] que os campos `name`, `description`, `pushedAt` e `url` são aceitos pela versão do `gh` do aluno (não testado: sem `gh` logado aqui).
7. **`py compara_vagas.py vagas_exemplo.csv minhas_habilidades.txt`** (14.6): 5 vagas, `python 5/5 sim`, `comunicacao 3/5 sim`, `sql 2/5 NAO` e as coberturas 67%, 83%, 60%, 80% e 100%.
8. **`Copy-Item exercicios\m14\14.7\plano-estudo.md meu-plano.md` e `code meu-plano.md`** (14.7): [CONFERIR] que o arquivo copia e que o comando `code` abre o VS Code.
9. **`@agent-professor ...`, `@agent-atualizador ...` e `@agent-corretor ...`** (14.7 e guia 10): [CONFERIR] que o autocompletar mostra os três (ver o teste 23 do módulo 4) e que o atualizador cria o branch `atualizacao/AAAA-MM-DD` e não faz merge.
10. **`git log -p | Select-String "sk-ant"`** (14.4 e guia 10): deve ficar vazio em um repositório limpo. [CONFERIR] a sintaxe em PS 5.1 e 7.
