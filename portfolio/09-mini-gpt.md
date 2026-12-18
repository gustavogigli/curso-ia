# Projeto 9. Mini-GPT treinado na obra de Machado de Assis

**Liberado após:** módulo 12 (capítulos 12.7 a 12.12). **Tempo:** 6 a 10 horas, mais o tempo de treino. **Custo:** zero de API; treino na CPU do seu notebook ou na GPU grátis do Google Colab.

## O que você vai construir

Um GPT pequeno, escrito do zero em PyTorch, que lê os romances de Machado de Assis (domínio público) e aprende a escrever letra por letra. O ponto de partida é o `mini_gpt.py` do capítulo 12.12. O produto final é um repositório público em que um desconhecido roda um comando, vê a perda cair e lê uma amostra de texto gerado, e em que você explica, com números, o que o modelo aprendeu e o que não aprendeu.

## O que isto mostra a um recrutador

- Que você entende a arquitetura transformer por dentro (atenção causal, residuais, LayerNorm, MLP), e não só chama uma API.
- Que sabe treinar um modelo de verdade: laço de treino, validação separada, AdamW, aquecimento, decaimento da taxa de aprendizado, clipping de gradiente.
- Que mede em vez de afirmar: perda inicial e final, perplexidade, tempo de treino, contagem de parâmetros, comparação com bigramas.
- Que escreve um README honesto, com limites e resultados reproduzíveis.
- Que respeita fontes: corpus em domínio público citado, aulas e repositórios de Andrej Karpathy creditados como inspiração, código próprio.

## Custo estimado, com a conta

| Item | Conta | Custo |
| --- | --- | --- |
| API de modelos | nenhuma chamada | US$ 0 |
| Treino na CPU (`cpu-rapido`) | 1.000 passos, de uns 3 a 15 minutos conforme o notebook (6 minutos na máquina de teste do curso) | US$ 0 (um pouco de energia) |
| Treino na CPU (`cpu-notebook`) | 2.000 passos, estimativa de 25 minutos | US$ 0 |
| Treino no Colab grátis (`colab`) | 5.000 passos numa GPU gratuita, sujeita a limites de uso | US$ 0 |
| Alternativa paga (opcional) | Colab Pro ou uma GPU de nuvem: confira o preço do dia | por sua conta |

## Funcionalidades (do mínimo ao desejável)

| Nível | Funcionalidade | Capítulo de apoio |
| --- | --- | --- |
| Mínimo | Baixar e preparar o corpus sozinho (`machado_dados.py`) | 12.7 |
| Mínimo | Modelo GPT, treino com perda de treino e de validação impressa | 12.10, 12.12 |
| Mínimo | Gerar texto a partir de um começo, com temperatura e top-k | 12.12 |
| Bom | Três tamanhos (`--preset`) e salvar/carregar o modelo | 12.12 |
| Bom | Tabela de comparação: chute, bigramas, MLP com embeddings, GPT | 12.7, 12.8 |
| Bom | Gráfico da perda de treino e de validação (matplotlib) | 10.14 |
| Desejável | Experimento com tokens BPE no lugar de caracteres, com perda por byte | 12.11 |
| Desejável | Notebook do Colab com o treino do preset `colab` e a amostra | 12.12 |
| Desejável | Estudo de ablação: sem máscara causal, sem residual, sem warmup | 12.9, 12.10 |

## Passo a passo

1. Crie o repositório público `mini-gpt-machado` no GitHub, vazio (capítulo 2.5), e clone em `~\cursos`:

```powershell
cd ~\cursos
git clone https://github.com/<seu-usuario>/mini-gpt-machado.git
cd mini-gpt-machado
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install matplotlib
```

2. Crie o `.gitignore` antes de qualquer arquivo grande:

```powershell
@(".venv/", "dados/", "*.pt", "__pycache__/") | Set-Content -Path .gitignore -Encoding ascii
git add .gitignore
git commit -m "chore: ignora ambiente, dados e pesos"
```

3. Copie `machado_dados.py` e `mini_gpt.py` do curso para a pasta, rode `python mini_gpt.py --preset cpu-rapido` e comite o primeiro funcionando (`feat: mini-gpt de caracteres nos romances de Machado`). Confirme que `dados\` não entrou no `git status`.
4. **Entenda antes de mudar.** Releia o código linha a linha com os capítulos 12.9 e 12.10 ao lado. Troque os nomes que você não gostar e escreva um comentário curto em cada classe dizendo o que ela faz. Um repositório de portfólio precisa soar como seu.
5. Meça a linha de base: salve em `resultados.md` a perda do chute ($`\ln V`$), do bigrama (12.7) e do MLP com embeddings (12.8). Comite.
6. Treine o `cpu-rapido` e anote perda inicial e final, tempo e parâmetros. Depois treine o `cpu-notebook` ou o `colab` e anote de novo. Comite os números e uma amostra de texto de cada.
7. Acrescente um gráfico: guarde as perdas durante o treino (lista em memória) e salve `perda.png` com `matplotlib`. Insira no README.
8. Faça pelo menos **um experimento seu** e documente: temperatura, tamanho do contexto, número de camadas, BPE no lugar de caracteres ou a ablação sem máscara causal. Escreva a hipótese, o resultado e a explicação.
9. Escreva o README com o modelo abaixo, adicione um `LICENSE` (MIT; capítulo 2.4) e inclua a seção de créditos.
10. Teste como um desconhecido: clone em outra pasta, crie um `.venv` novo, rode os comandos do README e confira que o corpus baixa sozinho e o treino roda.

## Estrutura do repositório

```text
mini-gpt-machado/
  mini_gpt.py         # modelo, treino e geração
  machado_dados.py    # baixa e prepara o corpus
  resultados.md       # tabela de comparação e experimentos
  perda.png           # gráfico da perda
  colab.ipynb         # (opcional) notebook para a GPU grátis
  requirements.txt    # torch e matplotlib
  .gitignore          # .venv, dados, pesos, __pycache__
  README.md
  LICENSE
```

## README modelo

```markdown
# Mini-GPT de Machado de Assis

Um GPT pequeno, escrito do zero em PyTorch, treinado letra por letra nos
romances de Machado de Assis (domínio público).

## O problema
Quero entender, na prática, o que um modelo de linguagem aprende. Este projeto
treina um transformer de 0,83 milhão de parâmetros em CPU, em cerca de 6 minutos.

## Como funciona
1. `machado_dados.py` baixa o corpus `machado` do NLTK (10 romances, 3 milhões de caracteres).
2. O texto vira números: 89 caracteres de vocabulário; 90% treino, 10% validação.
3. `mini_gpt.py` treina um GPT (4 blocos, 4 cabeças, 128 dimensões, contexto 128)
   para prever o próximo caractere.
4. Gera texto com temperatura e top-k.
Tecnologias: Python 3.14, PyTorch.

## Resultados
| Modelo | Perda de validação |
| --- | --- |
| chute uniforme | 4,49 |
| bigramas | 2,34 |
| MLP com embeddings | 1,93 |
| mini-GPT (1.000 passos) | 1,64 |

(exemplo de amostra gerada, gráfico `perda.png`, tempo de treino na sua máquina)

## Como rodar
(passo a passo testado no Windows: clonar, venv, instalar o PyTorch, `python mini_gpt.py --preset cpu-rapido`)

## Limites
O modelo aprendeu ortografia, pontuação e estilo, mas inventa palavras e não tem sentido:
é um exercício de arquitetura, não um escritor.

## O que aprendi
(3 a 5 linhas: o experimento que você fez e o que a perda mostrou)

## Créditos
Corpus: projeto NLTK (nltk_data), com a obra de Machado de Assis em domínio público.
Inspiração: "Let's build GPT" e o nanoGPT, de Andrej Karpathy. O código deste repositório é próprio.
```

## Critérios de pronto

- [ ] Um desconhecido roda o treino rápido seguindo só o README, no Windows, e o corpus baixa sozinho.
- [ ] Nenhum arquivo grande no repositório: `git ls-files` não lista `dados\`, `.pt` nem `.venv`.
- [ ] README com perda inicial, perda final, tempo, parâmetros e uma amostra gerada.
- [ ] Tabela de comparação com o chute, o bigrama e o GPT, com números medidos por você.
- [ ] Pelo menos um experimento próprio, com hipótese e conclusão.
- [ ] Seção de créditos citando o corpus e as aulas de Karpathy, e um `LICENSE`.
- [ ] Pelo menos 6 commits no padrão Conventional Commits.
- [ ] README com as quatro partes do [padrão](README.md#o-readme-de-todo-projeto).

## Para ir além

- [Let's build GPT: from scratch, in code, spelled out, de Andrej Karpathy](https://www.youtube.com/watch?v=kCc8FmEb1nY)
- [nanoGPT, de Andrej Karpathy](https://github.com/karpathy/nanoGPT)
- [Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/)
