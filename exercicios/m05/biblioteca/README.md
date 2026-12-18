# Biblioteca de prompts para economia

Prompts prontos e testáveis, usados no capítulo 5.10. Cada arquivo tem: quando usar, entradas, o prompt, saída esperada, casos de teste, critério de acerto, custo estimado e riscos.

| Arquivo | Tarefa | Documento de entrada |
| --- | --- | --- |
| `01-resumo-ata-copom.md` | Resumir uma ata do Copom em tabela com citação de parágrafo | Ata do Copom (PDF do bcb.gov.br) |
| `02-extracao-release-b3.md` | Extrair indicadores de um release de resultados para tabela | Release de resultados de empresa listada na B3 |
| `03-comparacao-comunicados.md` | Comparar dois comunicados ou duas atas do Copom | Dois PDFs do Banco Central |
| `04-leitura-focus.md` | Ler o Boletim Focus e destacar mudanças e pontos de atenção | Relatório de Mercado Focus (PDF) |

## Como usar

1. Baixe o documento da fonte oficial (links em cada arquivo). Não cole documentos longos nos arquivos da biblioteca: anexe o PDF no chat.
2. Copie o bloco "Prompt" para o Claude.ai (de preferência dentro de um Projeto, capítulo 5.2) e troque os campos entre `{{chaves duplas}}`.
3. Confira a saída contra o documento (Ctrl+F nas citações).
4. Rode os casos de teste (seção "Casos de teste") e anote o resultado na sua planilha (capítulo 5.9).

## Regras da biblioteca

- Todo prompt manda o modelo usar só o documento e responder "não consta" quando faltar informação.
- Nenhum prompt dá recomendação de investimento. É análise de texto, não conselho financeiro.
- Os valores numéricos citados nos arquivos servem para conferência; sempre cheque no documento, pois eles podem ter sido lidos com erro.
- No módulo 6 os mesmos prompts serão executados pela API, com medição de custo e acerto (módulo 9).

Fontes oficiais citadas (conferidas em 18/12/2026):

- Atas do Copom: https://www.bcb.gov.br/content/copom/atascopom/Copom283-not20261209283.pdf (ata 283, reunião de 8 e 9 de dezembro de 2026) e https://www.bcb.gov.br/content/copom/atascopom/Copom282-not20261104282.pdf (ata 282, 3 e 4 de novembro de 2026).
- Boletim Focus: https://www.bcb.gov.br/content/focus/focus/R20261211.pdf (11 de dezembro de 2026).
- Central de resultados da Petrobras: https://www.investidorpetrobras.com.br/resultados-e-comunicados/central-de-resultados/
- Central de resultados do Itaú Unibanco: https://www.itau.com.br/relacoes-com-investidores/resultados-e-relatorios/central-de-resultados/
