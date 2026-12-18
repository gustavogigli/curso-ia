# Exercícios do módulo 10: Python

Cada pasta `10.N` tem os arquivos do capítulo `10.N`: scripts de exemplo (que você roda e lê) e, quando há exercício de código, dois arquivos:

- `exercicios.py`: as funções para você completar (cada uma diz o que deve fazer);
- `testar.py`: confere o seu código. Rode com `python testar.py`. A saída mostra `[ok]`, `[falta]` (ainda não implementado) ou `[erro]` (com o motivo).

As soluções comentadas estão em `solucoes.md`. Tente antes de olhar.

## Preparação (uma vez)

```powershell
py -3.14 -m venv ~\cursos\venv-m10
~\cursos\venv-m10\Scripts\Activate.ps1
cd ~\cursos\curso-ia\exercicios\m10\10.9
pip install -r requirements.txt
```

Os capítulos 10.2 a 10.11 só usam a biblioteca padrão. O 10.12 em diante usa `numpy`, `pandas` e `matplotlib` (versões em `10.9\requirements.txt`). O 10.15 pode usar `anthropic` e `mcp` (opcional, instalados no próprio capítulo). A pasta `dados\` guarda amostras didáticas no formato real do Banco Central e do IBGE; `verificador.py` é o mini-verificador usado pelos `testar.py`.

## Lista por capítulo

| Capítulo | Exercícios | O que entregar |
| --- | --- | --- |
| 10.1 Rodando Python | Cálculo no REPL; script `meu_juro.py`; notebook com 3 células e o erro do kernel | O resultado anotado e a explicação do erro do kernel |
| 10.2 Variáveis e tipos | `valor_futuro`; `taxa_real` e `percentual_para_float`; `soma_exata` com `Decimal` | `10.2\exercicios.py` com `python testar.py` passando |
| 10.3 Strings e f-strings | `formatar_brl`; `data_iso` e `primeiro_numero`; `tabela` | `10.3\exercicios.py` passando |
| 10.4 Coleções | `acumulado`; `agrupar_por_ano`; `mais_frequentes` | `10.4\exercicios.py` passando |
| 10.5 Controle de fluxo | `leitura_juro_real`; `meses_para_dobrar` e `primeiro_acima`; `saldos_com_aporte` | `10.5\exercicios.py` passando |
| 10.6 Funções | `vpl`; `media_movel` e `aplicar`; `tir` | `10.6\exercicios.py` passando |
| 10.7 Erros e exceções | `converter_float_br`; `ler_serie_segura`; `com_retentativas` | `10.7\exercicios.py` passando |
| 10.8 Arquivos, JSON e CSV | `ler_pontos`; `salvar_csv_br`; `registrar_custo` e `somar_custos` | `10.8\exercicios.py` passando; abra o CSV no Excel |
| 10.9 Módulos, pip, venv e uv | Módulo próprio com `__main__`; recriar um ambiente com `requirements.txt`; projeto `uv` com `uv sync` | A saída dos comandos e a explicação do `uv.lock` |
| 10.10 Classes e objetos | `Posicao`; `Carteira`; `Conta` com `SaldoInsuficiente` | `10.10\exercicios.py` passando |
| 10.11 Type hints e ruff | Anotar `retorno` e `maior_alta`; `Ordem` e `resumo_ordens`; rodar `ruff` | `10.11\exercicios.py` passando e `ruff check` sem erros |
| 10.12 NumPy | `retornos_simples`; `beta_mqo` e `r_quadrado`; `mqo_completo` | `10.12\exercicios.py` passando |
| 10.13 pandas | `carregar_sgs`; `media_por_ano` e `acumulado_12m`; `meses_de_juro_real_alto` | `10.13\exercicios.py` passando; rode também com `--real` |
| 10.14 matplotlib | `grafico_linha`; `grafico_barras`; `painel` | `10.14\exercicios.py` passando e um PNG que você gostou |
| 10.15 async | `somar_depois`; `rodar_todas`; `rodar_limitado` | `10.15\exercicios.py` passando |

> Em cada capítulo, a seção "Exercícios" descreve os três níveis (básico, intermediário e desafio) e aponta para a pasta correspondente.

## Antes de commitar

Apague as pastas `__pycache__` (o `.gitignore` do repositório deve ignorá-las) e **não** versione o `.venv` nem a pasta `dados_reais\`, criada pelo `baixar_dados.py`.
