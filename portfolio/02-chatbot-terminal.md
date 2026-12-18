# Projeto 2. Chatbot de terminal com a API do Claude

**Liberado após:** módulo 6 (capítulos 6.4 a 6.6 e 6.12). **Tempo:** 4 a 6 horas. **Custo:** menos de US$ 0,10 no desenvolvimento inteiro.

## O que você vai construir

Um programa de linha de comando em que você conversa com o Claude: ele lembra da conversa, responde aos poucos (streaming), mostra quanto cada turno custou, salva e retoma conversas em arquivo, e não quebra quando a API falha. O tutor de macroeconomia do capítulo 6.5 é o ponto de partida. O produto final é um repositório público que qualquer pessoa clona e roda em cinco minutos.

## O que isto mostra a um recrutador

- Que você sabe usar uma API de modelo de linguagem de ponta a ponta: autenticação, mensagens, prompt de sistema, streaming.
- Que você controla custo (contador por turno e total) e trata erro (novas tentativas com espera crescente).
- Que você guarda segredos do jeito certo (nada de chave no código, `.env.example` no lugar do `.env`).
- Que você escreve um README que outra pessoa consegue seguir.

## Custo estimado, com a conta

Uma conversa de teste de 10 turnos, com o prompt de sistema do 6.5 (120 tokens), perguntas de 60 tokens e respostas de 180 tokens devolvidas ao histórico: entrada total $`E = 10 \times 120 + 60 \times 55 + 180 \times 45 = 12.600`$ tokens; saída de 300 tokens por turno (com raciocínio), ou 3.000 no total.

$$
C = \frac{12.600 \times 0{,}10 + 3.000 \times 0{,}50}{1.000.000} = 0{,}00276
$$

Cerca de US$ 0,003 por conversa de 10 turnos. Mesmo com 30 conversas de teste durante o desenvolvimento, o gasto total fica abaixo de US$ 0,10. Modelo usado: `claude-haiku-5-5`.

## Funcionalidades (do mínimo ao desejável)

| Nível | Funcionalidade | Capítulo de apoio |
| --- | --- | --- |
| Mínimo | Chat com histórico, prompt de sistema e comando `sair` | 6.5 |
| Mínimo | Custo por turno e acumulado | 6.4, 6.11 |
| Bom | Resposta em streaming | 6.6 |
| Bom | Novas tentativas com espera crescente e mensagens de erro claras | 6.12 |
| Bom | Comandos `/limpar`, `/custo`, `/salvar arquivo.json`, `/carregar arquivo.json` | 6.5 |
| Bom | Escolha de "persona" por argumento (`--persona tutor` ou `--persona analista`) | 5.2, 6.5 |
| Desejável | Limite de custo por sessão: avisa e para ao passar de US$ 0,05 | 6.11 |
| Desejável | Alternativa grátis: opção `--provedor gemini` usando a camada grátis | 6.13 |

## Passo a passo

1. Crie o repositório público `chatbot-terminal` no GitHub, vazio (capítulo 2.5), e clone em `~\cursos`:

```powershell
cd ~\cursos
git clone https://github.com/<seu-usuario>/chatbot-terminal.git
cd chatbot-terminal
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install anthropic
```

2. Antes de qualquer código, crie o `.gitignore` e o `.env.example` (capítulo 6.3) e comite:

```powershell
@(".venv/", ".env", "__pycache__/", "conversas/") | Set-Content -Path .gitignore -Encoding ascii
Set-Content -Path .env.example -Value "ANTHROPIC_API_KEY=cole-sua-chave-aqui" -Encoding ascii
git add .gitignore .env.example
git commit -m "chore: ignora segredos e ambiente virtual"
```

3. Copie o `chat_terminal.py` do capítulo 6.5 para a pasta, renomeie para `chat.py` e faça o primeiro commit funcional (`feat: chat com historico e prompt de sistema`).
4. Evolua uma funcionalidade por commit, na ordem da tabela. Mensagens no padrão Conventional Commits (capítulo 2.8). Para cada função nova, **organize o código em funções pequenas** (`ler_pergunta`, `chamar_modelo`, `mostrar_custo`), sem classes: o módulo 10 vai mostrar por que isso ajuda.
5. Troque `create` por `messages.stream` (capítulo 6.6) e use `get_final_message()` para o custo.
6. Envolva a chamada em `chamar_com_tentativas` (capítulo 6.12). Teste simulando falha de rede com `timeout=0.001`.
7. Gere o `requirements.txt` com as versões que funcionaram: `pip freeze > requirements.txt`. Confira o conteúdo: deve ter `anthropic` e suas dependências, e nada seu.
8. Teste do zero, como um desconhecido faria: clone o repositório em outra pasta, crie um `.venv` novo, `pip install -r requirements.txt`, configure a chave e rode. Se falhar, o README está incompleto.
9. Escreva o README com o modelo abaixo, adicione um `LICENSE` (capítulo 2.4) e publique. Inclua um print ou um trecho de conversa **sem nenhuma chave visível**.

## Estrutura do repositório

```text
chatbot-terminal/
  chat.py             # programa principal
  requirements.txt    # anthropic e dependências
  .env.example        # nomes das variáveis, valores falsos
  .gitignore          # .venv, .env, __pycache__, conversas
  README.md
  LICENSE
  conversas/          # conversas salvas (ignoradas pelo Git)
```

## README modelo

```markdown
# Chatbot de terminal

Converse com o Claude pelo terminal: histórico, streaming e custo por turno.

## O problema
Quero um jeito rápido e barato de conversar com um modelo sem abrir o navegador,
sabendo exatamente quanto cada pergunta custa (uma conversa de 10 turnos custa cerca de US$ 0,003).

## Como funciona
1. Lê a pergunta no terminal.
2. Envia o histórico inteiro, com um prompt de sistema, à Messages API (`claude-haiku-5-5`).
3. Mostra a resposta em streaming.
4. Imprime tokens e custo do turno e o acumulado.
5. Tenta de novo com espera crescente se a API falhar.
Tecnologias: Python 3.14, SDK `anthropic`.

## Como rodar
(passo a passo testado no Windows: clonar, venv, pip install -r requirements.txt,
 criar ANTHROPIC_API_KEY pela tela de variáveis de ambiente, python chat.py)
Custo estimado: US$ 0,003 por conversa de 10 turnos.

## O que aprendi
(3 a 5 linhas: o que mudou no custo quando a conversa cresceu, o que o streaming mudou na experiência, um erro que você enfrentou)
```

## Critérios de pronto

- [ ] Um desconhecido consegue rodar seguindo só o README, no Windows.
- [ ] Nenhuma chave no repositório: confira com `git log -p | Select-String "sk-ant"` (não pode aparecer nada).
- [ ] `.env.example` presente; `.env` ignorado.
- [ ] Custo por turno e acumulado impressos.
- [ ] Streaming funcionando e `stop_reason` conferido (`max_tokens` e `refusal` tratados).
- [ ] Erro de API (simule um) mostra mensagem clara e não derruba o programa sem explicação.
- [ ] Pelo menos 6 commits no padrão Conventional Commits.
- [ ] README com as quatro partes do [padrão](README.md#o-readme-de-todo-projeto).

## Para ir além

- [Streaming de mensagens](https://platform.claude.com/docs/en/build-with-claude/streaming)
- [Tratamento de erros](https://platform.claude.com/docs/en/api/handle-errors)
- [Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/)
