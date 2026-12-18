# Guia: deixe seu perfil do GitHub apresentável

Recrutadores passam menos de um minuto no seu perfil. Este guia transforma esse minuto em vantagem. Faça os passos 1 a 4 agora (depois do módulo 2) e volte aos passos 5 e 6 a cada projeto novo.

## 1. Foto, nome e bio

Em **Settings → Public profile**:

| Campo | Recomendação | Exemplo |
| --- | --- | --- |
| Foto | Rosto visível, fundo simples | |
| Name | Nome e sobrenome reais | Gustavo ... |
| Bio | Quem você é + o que constrói, até 160 caracteres | Economia @ Insper. Construo agentes de IA e ferramentas com dados do Banco Central. |
| Location | Cidade | São Paulo, Brasil |
| Links | LinkedIn e site pessoal (projeto 1) | |

## 2. README de perfil

O repositório com **exatamente o mesmo nome do seu usuário** (por exemplo `gustavogigli/gustavogigli`), público e com um `README.md`, aparece no topo do seu perfil ([documentação](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme)). Modelo:

```markdown
## Oi, eu sou o Gustavo 👋

Estudo Economia no Insper e aprendo IA construindo projetos com dados reais
do Banco Central, do IBGE e do mercado.

**Agora:** curso completo de IA, do terminal a agentes e transformers.

### Projetos
- [curso-ia](https://github.com/<usuario>/curso-ia): o curso que estou fazendo, com site de estudo publicado.

### Contato
[LinkedIn](...) · [Site](https://<usuario>.github.io)
```

Regra: menos é mais. Evite dezenas de selos e estatísticas automáticas; o que impressiona são projetos.

## 3. Repositórios fixados

Você pode fixar até 6 repositórios no perfil (**Customize your pins**). Fixe os melhores projetos do portfólio, não os de treino. Agora: `curso-ia` e o site pessoal.

## 4. Cada repositório com descrição e tópicos

Na página do repositório, clique na engrenagem ao lado de **About**:

- **Description**: uma frase ("RAG sobre as atas do Copom com busca híbrida e avaliação").
- **Website**: o link do GitHub Pages, quando houver.
- **Topics**: 3 a 6 palavras-chave (`python`, `llm`, `rag`, `banco-central`, `economia`).

## 5. README profissional em todo projeto

Use o [padrão de README](README.md#o-readme-de-todo-projeto) do portfólio: o problema, como funciona, como rodar, o que aprendi. Um README bom vale mais que código sofisticado sem explicação.

## 6. Atividade constante, sem truques

O gráfico de contribuições mostra commits ao longo do ano. Ele fica verde naturalmente se você estuda com frequência e faz commits pequenos (capítulo 2.8). Não faça commits vazios nem automáticos para pintar o gráfico: quem contrata percebe, e o histórico vira ruído.

## Checklist

- [ ] Foto, nome, bio, localização e links preenchidos
- [ ] README de perfil publicado
- [ ] `curso-ia` público e fixado, com descrição, site e tópicos
- [ ] Site pessoal publicado e fixado
- [ ] Nenhum segredo (`.env`, chave de API) em nenhum repositório
