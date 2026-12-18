# CLAUDE.md: instruções do projeto curso-ia

Este repositório é um curso completo de IA, do zero ao avançado, escrito para um único aluno.
Ele é independente: não conecte o conteúdo a nenhum outro projeto.

## O aluno

- Gustavo, estudante de Economia no Insper (3º semestre), em São Paulo.
- Usa Windows. Começou o curso sem nunca ter programado nem aberto um terminal.
- Sabe bem cálculo multivariável, estatística, probabilidade e uma base de econometria. Use isso nos módulos de ML e deep learning.
- Já usa o Claude Code e a extensão do Claude no Chrome.
- O computador dele já tem o Anaconda instalado (pasta `anaconda3`).

## Como escrever (siga sempre)

1. Analogia simples primeiro, teoria depois.
2. Exemplo numérico concreto em todo conceito ("um prompt de 2.000 tokens no Haiku 5.5 custa US$ 0,0002").
3. Formatos estruturados: tabelas, passos numerados, listas curtas.
4. Matemática passo a passo, com cada variável nomeada e a fórmula citada.
5. Texto direto. Cada parágrafo ensina algo novo; não repita ideias.
6. Exemplos de economia e finanças sempre que couber (Banco Central, Copom, Selic, IPCA, empresas da B3, dados do IBGE).
7. Português do Brasil. Termo técnico em inglês com a tradução na primeira vez: "embedding (vetor de significado)".
8. Frases curtas. Evite travessão (—); prefira ponto, vírgula ou dois-pontos.
9. Fale com o aluno por "você".

## Formato obrigatório de cada capítulo

Cada capítulo é um `##` com número e título, e tem exatamente estas seções `###`, nesta ordem:

```
## 1.2 Navegar entre pastas

### Por que isso importa
(2 a 3 linhas)

### Analogia

### Conceito

### Exemplo numérico

### Mão na massa
(passo a passo numerado; todo bloco de código seguido da caixa "Lendo o código";
 todo comando seguido de "O que você deve ver")

### Erros comuns
(tabela: Mensagem ou sintoma | Causa | Como resolver)

### Exercícios
(3 níveis: básico, intermediário, desafio; soluções em exercicios/mXX/)

### Quiz
(uma linha apontando para o site e para quizzes/mXX.json)

### Resumo
(tabela)

### Para ir além
(links oficiais primeiro, depois o melhor material gratuito; só links testados)
```

Módulos são `#` no formato `# Módulo 1. Terminal`. Logo abaixo do título do módulo vem uma linha
`<!-- bloco: A -->` e um parágrafo curto de abertura.

### Caixas especiais (alertas do GitHub, que o site também estiliza)

Caixa "Lendo o código", obrigatória depois de todo bloco de código até o módulo 10:

```
> [!NOTE]
> **Lendo o código**
> - `cd Documentos`: `cd` muda de pasta; `Documentos` é o destino.
```

Analogias usam `> [!TIP]`; cuidados e riscos usam `> [!WARNING]`; perigo real (apagar arquivos, vazar chave) usa `> [!CAUTION]`.

"O que você deve ver" vem como um bloco ```text logo depois de `**O que você deve ver:**`.

Blocos de código sempre com a linguagem: ```powershell, ```python, ```text, ```json, ```yaml, ```html, ```markdown, ```bash (só quando for Git Bash).

### Matemática

- Fórmula em destaque: em linhas próprias, entre `$$` e `$$`.
- Fórmula no meio da frase: `` $`x^2`$ `` (estilo do GitHub).
- Nunca use `$` sozinho para matemática: o texto fala de dólares (US$) o tempo todo.

## Regras de qualidade

1. Pesquise na web antes de afirmar qualquer coisa que muda com o tempo: modelos, preços, ferramentas, versões.
2. Nunca invente link. Teste cada link. Fontes oficiais primeiro.
3. Todo comando e todo código precisa rodar no Windows (PowerShell 5.1 do Windows 11 e PowerShell 7). Teste antes.
4. Ao escrever capítulos em paralelo, faça uma revisão final de consistência: tom, termos, referências cruzadas.
5. Um commit por capítulo, com mensagem clara no padrão Conventional Commits, por exemplo `docs(m01): capítulo 1.2 navegar entre pastas`.

## Custos

- Teto do aluno: US$ 20 por mês em API, somando tudo. O curso mira no máximo US$ 10 por mês.
- Padrão nos exercícios: o modelo mais barato que resolve (hoje o Claude Haiku 5.5). Suba de modelo só quando fizer diferença.
- Todo exercício que usa API mostra o custo estimado, com a conta.
- Quando houver alternativa gratuita boa, mostre as duas opções.

## Estrutura do repositório

| Caminho | O que é |
| --- | --- |
| `APOSTILA.md` | A apostila única, fonte de todo o texto |
| `glossario.md` | Glossário; alimenta a busca e os flashcards do site |
| `quizzes/mXX.json` | Perguntas de quiz por módulo |
| `provas/` | Provas por bloco (`bloco-a.md` e `bloco-a.json`) e prova final |
| `provas/gabaritos/` | Gabaritos, separados das provas |
| `exercicios/mXX/` | Arquivos iniciais e `solucoes.md` por módulo |
| `portfolio/` | Guias dos projetos de portfólio |
| `site/src/` | Código-fonte do site (HTML, CSS, JS) |
| `site/vendor/` | Bibliotecas embutidas (marked, KaTeX, fontes) e suas licenças |
| `site/index.html` | Gerado por `python build.py`. Nunca edite à mão |
| `.claude/agents/` | Subagentes: professor, corretor, atualizador |

Depois de mudar a apostila, os quizzes, as provas ou o glossário, rode `python build.py`.

## Formato dos quizzes (`quizzes/mXX.json`)

```json
{
  "modulo": 1,
  "titulo": "Terminal",
  "capitulos": {
    "1.2": [
      {
        "pergunta": "Texto da pergunta",
        "opcoes": ["A", "B", "C", "D"],
        "correta": 2,
        "explicacao": "Por que a C está certa e por que as outras estão erradas."
      }
    ]
  }
}
```

`correta` é o índice da opção, começando em 0. Cada capítulo tem de 5 a 10 perguntas.

## Formato das provas objetivas (`provas/bloco-x.json` e `provas/gabaritos/bloco-x.json`)

A prova traz as questões sem resposta; o gabarito traz, pela mesma `id`, a resposta e a explicação.
Cada questão informa o `capitulo`, para o corretor e o site indicarem o que revisar.

## Fases do projeto

1. Plano aprovado em 18/12/2026.
2. Repositório, site e módulos 0 a 2, com prova do bloco A.
3. Blocos B a E e prova final escritos em 18/12/2026, a pedido do aluno (tudo de uma vez, em vez de um bloco por vez).
4. Em diante: conferir no Windows os itens de `notas/verificar-no-windows.md`, atualizar com o subagente atualizador e o projeto final.
