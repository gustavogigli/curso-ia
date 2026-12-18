# Projeto 1. Site pessoal no GitHub Pages

**Liberado após:** módulo 2. **Tempo:** 3 a 5 horas. **Custo:** zero.

## O que você vai construir

Um site simples em `https://<seu-usuario>.github.io`, com quem você é, o que estuda, os projetos do curso (que vão entrar aqui conforme ficarem prontos) e como falar com você. É a primeira coisa que um recrutador vê quando procura seu nome.

## Por que um repositório especial

O GitHub trata o repositório chamado exatamente `<seu-usuario>.github.io` como o seu **site de usuário**: ele é publicado na raiz do endereço, sem o `/nome-do-repositório` no final. Existe um por conta ([about GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages)).

## Passo a passo

1. No GitHub, crie o repositório público `<seu-usuario>.github.io`, vazio (capítulo 2.5).
2. Na sua máquina:

```powershell
cd ~\cursos
mkdir site-pessoal
cd site-pessoal
git init
code index.html
```

3. No VS Code, escreva um `index.html` com: seu nome, uma frase de apresentação ("Estudante de Economia no Insper que aprende IA construindo projetos"), uma seção **Projetos** (comece com o próprio curso publicado no 2.13) e uma seção **Contato** (GitHub, LinkedIn, e-mail que você queira tornar público).
4. Peça ajuda ao Claude Code para o visual, mas leia cada linha antes de aceitar (capítulo 2.10 para desfazer o que não gostar). Mantenha simples: um arquivo HTML, um CSS, sem frameworks.
5. Faça commits pequenos com boas mensagens (capítulo 2.8), conecte o remoto e faça o `push` (capítulo 2.5).
6. Em **Settings → Pages**, escolha a fonte de publicação. Para um site de um arquivo só, **Deploy from a branch**, branch `main`, pasta `/ (root)` é suficiente ([configurar a fonte de publicação](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)).
7. Em um ou dois minutos o site aparece em `https://<seu-usuario>.github.io`.

## Critérios de pronto

- [ ] Abre no celular sem quebrar o layout.
- [ ] Tem link para o repositório `curso-ia` e para o site do curso.
- [ ] README do repositório com as quatro partes do [padrão de README](README.md#o-readme-de-todo-projeto).
- [ ] Pelo menos 5 commits com mensagens no padrão Conventional Commits.
- [ ] Nenhuma informação pessoal que você não queira pública (telefone, endereço).

## Para ir além

- [GitHub Pages: guia rápido oficial](https://docs.github.com/en/pages/quickstart)
- [Limites do GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
