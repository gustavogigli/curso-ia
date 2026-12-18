# Curso de IA: do zero ao avançado

Curso completo de Inteligência Artificial em português, escrito para quem nunca programou: do primeiro comando no terminal até agentes de IA, RAG, machine learning e um mini-GPT treinado do zero. Os exemplos usam economia e finanças (Banco Central, Copom, IPCA, empresas da B3).

## Como estudar

**Comece pelo hub:** [Curso de IA, hub de estudo](https://claude.ai/artifact/AegBaS1aZE1qsciKNXNeAM). Ele abre no computador e no celular, com a mesma conta do Claude, e guarda o progresso na conta.

1. Na tela **Trilha**, toque em **Começar** (depois, **Continuar**). O hub sempre mostra o próximo passo.
2. Leia o capítulo, faça os exercícios no computador e o quiz no fim. Com 70% no quiz, o próximo capítulo abre.
3. No fim de cada bloco, a prova abre. Com 70% na parte objetiva, o bloco seguinte abre. As partes discursiva e prática você entrega ao subagente `corretor` no Claude Code.
4. Soluções, arquivos dos exercícios (para copiar ou baixar em .zip) e guias dos projetos ficam dentro do hub.

Sem internet, abra `site/index.html` com dois cliques: é o mesmo hub, com o progresso guardado só naquele navegador.

## O que tem aqui

| Caminho | O que é |
| --- | --- |
| [APOSTILA.md](APOSTILA.md) | A apostila completa, fonte de todo o texto |
| `site/index.html` | O hub de estudo: trilha que abre uma etapa por vez, quizzes, provas, soluções, arquivos, projetos, flashcards, glossário |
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
