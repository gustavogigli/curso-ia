# Agente de pesquisa de empresas

Agente em Python que pesquisa uma empresa da B3 na web, registra cada número com a fonte, faz as contas com uma calculadora segura, consulta Selic e IPCA no Banco Central e salva um relatório em Markdown. Um verificador confere se todo número do relatório tem origem rastreável.

## O problema
Montar uma ficha de empresa (margem, crescimento, alavancagem, cobertura de juros) leva 30 a 60 minutos à mão e é fácil copiar um número errado. O agente faz a primeira versão em cerca de 1 a 2 minutos, por cerca de US$ 0,06 a US$ 0,12, e mostra de onde veio cada número.

## Como funciona
1. A busca na web da Anthropic (`web_search_20260209`) acha o release de resultados.
2. `registrar_dado` guarda cada número bruto com a URL da fonte.
3. `calculadora` (sem `eval`) faz todas as contas.
4. `serie_bcb` traz a Selic (432) e o IPCA (433) do SGS.
5. `salvar_relatorio` grava `relatorios/TICKER_data.md`.
6. `verificar.py` reprova números sem origem e fontes que não apareceram na busca.
Tetos: US$ 0,25 por execução, 14 passos, 5 buscas. A trajetória fica em `trajetorias/`.
Tecnologias: Python 3.14, SDK `anthropic` 2.22.

## Como rodar
```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python testes_sem_chave.py     # sem chave, sem custo
python agente.py WEGE3         # precisa de ANTHROPIC_API_KEY (variável de ambiente do usuário)
```
Custo estimado: US$ 0,06 a US$ 0,12 por empresa (tokens do Haiku 5.5 mais US$ 0,01 por busca).

## O que aprendi
(escreva 3 a 5 linhas: quanto custou de verdade, um número que o verificador pegou, o que a busca na web errou)

## Aviso
Não é recomendação de investimento.
