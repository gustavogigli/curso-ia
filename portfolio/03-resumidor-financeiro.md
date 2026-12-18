# Projeto 3. Resumidor de relatórios e notícias financeiras com saída estruturada

**Liberado após:** módulo 6 (capítulos 6.7 a 6.11). **Tempo:** 6 a 10 horas. **Custo:** menos de US$ 0,30 no desenvolvimento inteiro.

## O que você vai construir

Uma ferramenta de linha de comando que lê um release de resultados em PDF (ou uma notícia em texto) e devolve **dois produtos**: um JSON validado com os números do trimestre (receita, lucro, EBITDA, margem) e um resumo em português com riscos e destaques, cada número com a página de origem. Há um modo em lote para processar uma pasta com vários releases pela metade do preço e uma estimativa de custo antes de qualquer gasto.

## O que isto mostra a um recrutador

- Que você sabe transformar texto bagunçado em **dados estruturados e validados** (Pydantic e JSON Schema), a tarefa mais comum de IA em empresas.
- Que você conhece limites do modelo: confere números, aceita "não consta", valida regras de negócio.
- Que você sabe medir e reduzir custo: contagem prévia de tokens, lote, cache.
- Que você escreve em um domínio que entende: finanças.

## Custo estimado, com a conta

Um release de 12 páginas custa na entrada, no pior caso da documentação (3.000 tokens de texto mais 1.568 de imagem por página), $`12 \times 4.568 = 54.816`$ tokens; mais 500 de instruções:

$$
C_{ent} = \frac{55.316 \times 0{,}10}{1.000.000} = 0{,}0055
$$

Saída: um JSON de 300 tokens e um resumo de 400, com raciocínio, uns 1.200 tokens: $`1.200 \times 0{,}50 / 10^6 = 0{,}0006`$. Total: **cerca de US$ 0,006 por release**. Para 10 releases em desenvolvimento: US$ 0,06; no modo em lote (metade), US$ 0,03. Refazer os testes 20 vezes por release custaria uns US$ 1,20 no total, e por isso o projeto tem um cache de resultados em disco (passo 7), para você não pagar de novo pela mesma execução. Modelo: `claude-haiku-5-5`; o Sonnet 5.5 só para comparar (US$ 0,11 por release).

## Funcionalidades

| Nível | Funcionalidade | Capítulo |
| --- | --- | --- |
| Mínimo | `python resumir.py release.pdf` imprime o JSON validado | 6.7, 6.8 |
| Mínimo | Contagem de tokens e custo estimado **antes** de chamar o modelo, com recusa acima de um limite | 6.11 |
| Bom | Campos: empresa, trimestre, receita líquida, lucro líquido, EBITDA, margem EBITDA (em R$ milhões e %), cada um com `pagina`, e uma lista de riscos | 6.7 |
| Bom | Regras de validação em Python: lucro menor que receita; margem entre 0 e 100; campo ausente vira `null`, nunca um chute | 6.7 |
| Bom | Resumo em Markdown de 5 tópicos, salvo em `saidas/` | 6.4 |
| Bom | Modo `--lote pasta/` com a Batch API | 6.10 |
| Desejável | Cache em disco: o hash do PDF vira o nome do resultado, e não se paga duas vezes | 6.9 (ideia) |
| Desejável | Notícia em texto (arquivo `.txt`): mesmo molde, campos adaptados (`empresa`, `evento`, `sentimento`) | 6.7 |
| Desejável | Comparação Haiku x Sonnet em 3 releases, com tabela de custo e acertos | 6.11, módulo 9 |

## Passo a passo

1. Crie o repositório público `resumidor-financeiro` (capítulo 2.5), clone, crie o `.venv`, instale `anthropic` e prepare `.gitignore` e `.env.example` como no projeto 2. No `.gitignore`, inclua também `saidas/` e `pdfs/`.
2. Escolha de 3 a 5 releases de empresas da B3 de **fontes públicas** (site de relações com investidores de cada empresa). **Não comite os PDFs**: eles ficam em `pdfs/` (ignorada) e o README informa onde baixar cada um. Para o desenvolvimento, comece com o release da WEG usado no capítulo 6.8.
3. Escreva o molde Pydantic (capítulo 6.7), com `pagina` em cada número e `Optional[float]` onde pode faltar. Peça no prompt: "se não constar, use null e escreva 'não consta' na justificativa".
4. Escreva a leitura do PDF em base64 e a chamada com `messages.parse()` (capítulos 6.7 e 6.8). Imprima o JSON.
5. Antes da chamada, use `count_tokens` e o dicionário de preços do capítulo 6.11. Se a entrada passar de 100 mil tokens, recuse.
6. Valide o resultado: escreva uma função `validar(resultado)` que devolve a lista de problemas (lucro maior que receita, margem fora de 0 a 100, página fora do intervalo). Dê a ela 3 casos de teste com `assert`.
7. Para cada release, calcule o **gabarito à mão** (abra o PDF e anote receita, lucro, EBITDA) e compare com a saída: registre acertos e erros numa tabela do README. Esse é o seu primeiro mini-eval (módulo 9).
8. Acrescente o modo em lote (capítulo 6.10): `--lote pdfs/` cria um lote com um pedido por PDF, grava o id em `saidas/lote_id.txt`, e um segundo comando `--coletar` lê os resultados.
9. Opcional: cache em disco por hash do arquivo (`hashlib.sha256`), para não repetir chamadas já feitas.
10. Escreva o README (modelo abaixo) com a **tabela de acertos**, o custo medido por release e uma seção "Limitações" honesta.

## Estrutura do repositório

```text
resumidor-financeiro/
  resumir.py          # linha de comando
  molde.py            # classes Pydantic (ResumoTrimestre)
  validar.py          # regras de validação e testes com assert
  custos.py           # preços e função de custo (capítulo 6.11)
  requirements.txt
  .env.example
  .gitignore          # .venv, .env, pdfs/, saidas/
  README.md
  LICENSE
  pdfs/               # você baixa; não vai para o Git
  saidas/             # resultados; não vai para o Git
```

## README modelo

```markdown
# Resumidor de releases de resultados

Lê o release de uma empresa da B3 em PDF e devolve os números do trimestre em JSON validado.

## O problema
Analistas leem dezenas de releases por trimestre e copiam números para planilhas à mão.
Esta ferramenta extrai os números com a página de origem, valida regras básicas e
custa cerca de US$ 0,006 por release.

## Como funciona
1. Lê o PDF e conta os tokens (grátis) para estimar o custo.
2. Envia o PDF ao `claude-haiku-5-5` pedindo saída estruturada (JSON Schema via Pydantic).
3. Valida o resultado com regras em Python.
4. Salva JSON e resumo em Markdown.
5. Modo em lote (metade do preço) para pastas com vários releases.
Tecnologias: Python 3.14, `anthropic`, `pydantic`.

## Como rodar
(passo a passo testado no Windows; onde baixar cada PDF; comandos; custo estimado)

## Resultados
(tabela: empresa | campo | gabarito | extraído | acertou?)

## Limitações
(onde errou, por quê, o que você faria a seguir)

## O que aprendi
```

## Critérios de pronto

- [ ] Roda em um PDF novo, que você não usou no desenvolvimento, sem mexer no código.
- [ ] A saída é sempre JSON válido para o molde; `stop_reason` é conferido.
- [ ] O custo estimado antes da chamada e o custo real depois estão impressos; a diferença é explicada no README.
- [ ] Tabela de acertos contra o gabarito manual em pelo menos 3 empresas.
- [ ] Modo em lote funcionando em pelo menos 3 PDFs.
- [ ] Nenhum PDF e nenhuma chave no repositório (confira com `git ls-files`).
- [ ] Seção "Limitações" honesta, com pelo menos dois erros reais do modelo ou do seu código.
- [ ] README com as quatro partes do [padrão](README.md#o-readme-de-todo-projeto).

## Para ir além

- [Saídas estruturadas](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)
- [Suporte a PDF](https://platform.claude.com/docs/en/build-with-claude/pdf-support)
- [Processamento em lote](https://platform.claude.com/docs/en/build-with-claude/batch-processing)
- [Preços](https://platform.claude.com/docs/en/about-claude/pricing)
