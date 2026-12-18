# Curso de IA: do zero ao avançado

Curso completo de Inteligência Artificial em português, escrito para quem nunca programou: do primeiro comando no terminal até agentes de IA, RAG, machine learning e um mini-GPT treinado do zero. Os exemplos usam economia e finanças (Banco Central, Copom, IPCA, empresas da B3).

## Como estudar

1. Abra `site/index.html` com dois cliques. O site funciona sem internet e guarda o seu progresso no navegador.
2. Leia um capítulo por vez, faça os exercícios no seu computador e o quiz no site.
3. Ao fim de cada bloco, faça a prova no **Modo prova** e peça a correção ao subagente `corretor` no Claude Code.

Depois do módulo 2, o site também fica publicado no GitHub Pages.

## O que tem aqui

| Caminho | O que é |
| --- | --- |
| [APOSTILA.md](APOSTILA.md) | A apostila completa, fonte de todo o texto |
| `site/index.html` | O app de estudo: sumário, busca, progresso, quizzes, flashcards, modo prova, glossário |
| [exercicios/](exercicios/) | Arquivos iniciais e soluções, por módulo |
| [quizzes/](quizzes/) | Perguntas dos quizzes, em JSON |
| [provas/](provas/) | Provas por bloco e prova final (gabaritos em `provas/gabaritos/`) |
| [portfolio/](portfolio/) | Guias dos 10 projetos de portfólio e do perfil do GitHub |
| [glossario.md](glossario.md) | Glossário com os termos de cada capítulo |
| [notas/](notas/) | Notas de apoio, como a avaliação das skills da comunidade |
| `.claude/agents/` | Subagentes do Claude Code: `professor`, `corretor`, `atualizador` |
| [CLAUDE.md](CLAUDE.md) | Regras do projeto para o Claude Code |

## Currículo

São 15 módulos e 169 capítulos, com 1.201 perguntas de quiz, 6 provas (uma por bloco e a final) e 10 projetos de portfólio. Os capítulos ensinam a rodar tudo no Windows; os pontos que ainda precisam ser conferidos no seu computador estão em [notas/verificar-no-windows.md](notas/verificar-no-windows.md).

| Bloco | Módulos | Situação |
| --- | --- | --- |
| A. Fundação | 0. Preparando o computador · 1. Terminal · 2. Git e GitHub | Publicado |
| B. Entendendo a IA | 3. Como um LLM funciona · 4. Programar com IA · 5. Prompt engineering e engenharia de contexto · 6. APIs de modelos | Publicado |
| C. Agentes | 7. Agentes de IA · 8. RAG e embeddings · 9. Qualidade, segurança e produção | Publicado |
| D. Fundamentos técnicos | 10. Python · 11. Machine learning clássico · 12. Deep learning e transformers | Publicado |
| E. Avançado | 13. Tópicos avançados · 14. Fronteira e carreira | Publicado |

## Usando os subagentes

Dentro da pasta do curso, abra o Claude Code (`claude`) e peça, por exemplo:

- `use o professor para me explicar o PATH de novo, com outro exemplo`
- `use o corretor para corrigir meus exercícios do módulo 1`
- `use o atualizador para conferir links e versões da apostila`

## Atualizar o site depois de mudar a apostila

```powershell
python build.py
```

O script só usa a biblioteca padrão do Python e gera `site/index.html` com tudo embutido. A cada `git push` na `main`, uma GitHub Action roda o mesmo script e publica o site.

## Créditos

Bibliotecas embutidas no site: [marked](https://github.com/markedjs/marked) (MIT), [KaTeX](https://katex.org) (MIT), fontes Inter e JetBrains Mono (SIL Open Font License). Licenças completas em `site/vendor/LICENSES.md`.
