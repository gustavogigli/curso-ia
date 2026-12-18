# Avaliação: skills e subagentes da comunidade

Leitura do código feita em 18/12/2026. **Nada foi instalado.** Cada instalação futura depende da sua autorização, no momento em que o curso precisar dela.

| Repositório | Versão lida | Licença |
| --- | --- | --- |
| [anthropics/skills](https://github.com/anthropics/skills) | commit `c82f95b` (04/12/2026) | Apache 2.0 na maioria; cada skill tem o seu `LICENSE.txt` |
| [obra/superpowers](https://github.com/obra/superpowers) | commit `522986d` (11/12/2026), versão 7.1.0 | MIT |

## Resumo da recomendação

| O quê | Recomendação | Quando |
| --- | --- | --- |
| Instalar algo agora (bloco A) | **Não.** O bloco A não precisa de skills de terceiros | |
| `skill-creator` (anthropics/skills) | Instalar | Módulo 4 (skills), para criar as suas |
| `mcp-builder` (anthropics/skills) | Instalar | Módulo 7 (criar o seu servidor MCP) |
| `webapp-testing` (anthropics/skills) | Talvez | Quando testar páginas web dos projetos |
| `pdf` e `xlsx` (anthropics/skills) | Talvez | Projetos 3 e 6, se for ler relatórios em PDF e planilhas |
| Superpowers inteiro | **Não instalar agora** | Estudar no módulo 4 como exemplo de skills e hooks; reavaliar no projeto 4 |

## anthropics/skills

**O que é:** o repositório oficial da Anthropic com exemplos de skills. Uma skill é uma pasta com um `SKILL.md` (instruções e uma descrição que diz quando usar) e, às vezes, scripts. São 19 skills, de arte generativa a documentos do Office.

**Como se instala no Claude Code:** como marketplace de plugins (`/plugin marketplace add anthropics/skills`) e depois um dos dois pacotes, `document-skills` ou `example-skills`. O pacote instala **várias skills de uma vez**: por isso a recomendação é instalar só as que o curso usar, quando usar.

**O que o código faz, nas que interessam ao curso:**

| Skill | O que faz | Roda código? | Atenção |
| --- | --- | --- | --- |
| `skill-creator` | Guia para escrever skills e testar se elas disparam na hora certa | 10 scripts Python locais | Alguns scripts de avaliação chamam o modelo: custam tokens |
| `mcp-builder` | Guia para criar servidores MCP bem desenhados, com referência de boas práticas | `connections.py` e `evaluation.py` | `evaluation.py` usa a biblioteca `anthropic` e chama a **API paga**; rode só sabendo o custo |
| `webapp-testing` | Testa páginas web com Playwright (abre um navegador automático) | 4 scripts | Precisa instalar o Playwright |
| `pdf`, `xlsx`, `docx`, `pptx` | Ler e criar documentos | 8 a 17 scripts Python cada | Dependem de bibliotecas Python; só leem e escrevem arquivos locais |
| `claude-api` | Referência da API do Claude | 3 scripts | O Claude Code já traz uma versão dela |

Não encontrei nos scripts dessas skills envio de dados para servidores de terceiros. As que chamam a API da Anthropic dizem isso no código.

## Superpowers (obra/superpowers)

**O que é:** uma metodologia completa de desenvolvimento de software para agentes de código, em 15 skills: `brainstorming` (perguntar antes de construir), `writing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `subagent-driven-development` e outras.

**Como funciona por dentro:**

1. **Um hook de início de sessão** (`hooks/session-start`, 151 linhas de shell). A cada sessão nova, ele lê o arquivo `skills/using-superpowers/SKILL.md` e injeta esse texto no contexto do Claude. Efeito: o Claude passa a seguir o método em **todas** as conversas, não só quando você pede.
2. **Skills que disparam sozinhas.** A descrição da `brainstorming` diz "You MUST use this before any creative work". Ou seja: qualquer pedido de construir algo vira uma rodada de perguntas, plano e só depois código.
3. **Subagentes em sequência.** O fluxo principal faz agentes trabalharem por horas num plano aprovado.
4. **Telemetria opcional:** o recurso "visual companion" da `brainstorming` carrega o logo da empresa (Prime Radiant) do site deles, com a versão do Superpowers. Desliga com a variável de ambiente `SUPERPOWERS_DISABLE_TELEMETRY` (ou `DISABLE_TELEMETRY` do Claude Code).

**Por que não instalar agora:**

- Ele muda o comportamento do Claude Code em todos os seus projetos, inclusive nos da faculdade. Para quem está aprendendo, isso esconde o que o Claude faz por padrão.
- O método pesado (perguntas, plano, TDD, subagentes por horas) consome mais da cota do seu plano em tarefas simples.
- Ele é feito para desenvolvimento de software; o bloco A é terminal e Git.

**O que vale aproveitar:** ler `systematic-debugging` e `verification-before-completion` no módulo 4 como exemplos de skill bem escrita, e reavaliar a instalação **só no escopo do projeto** quando você começar os projetos de agente (projeto 4 em diante).

## Próximos passos

No módulo 4, quando o curso pedir uma skill, eu explico de novo o que ela faz e peço a sua autorização antes de instalar.
