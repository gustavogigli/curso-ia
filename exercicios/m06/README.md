# Exercícios do módulo 6: APIs de modelos

Todos os exercícios com API usam o `claude-haiku-5-5` e custam centavos de dólar ou menos. O módulo inteiro, se você fizer tudo, fica abaixo de US$ 1. Soluções comentadas em [`solucoes.md`](solucoes.md). Projeto de trabalho: `~\cursos\api-claude` (ambiente virtual criado no 6.4).

| Cap. | Seção | Exercícios | O que entregar | Arquivos |
| --- | --- | --- | --- | --- |
| 6.1 | [Exercícios do 6.1](../../APOSTILA.md) | Série 432 e formato CSV; IPCA de 12 meses; requisição escrita à mão | Saídas do PowerShell e o texto da requisição | nenhum (só PowerShell) |
| 6.2 | [Exercícios do 6.2](../../APOSTILA.md) | Contas de custo; orçamento mensal; criar e revogar uma chave descartável | Contas escritas e 3 linhas sobre a revogação | nenhum |
| 6.3 | [Exercícios do 6.3](../../APOSTILA.md) | `.env` ignorado; erro de comitar o `.env`; plano de resposta a vazamento | Comandos e saídas; runbook de 5 linhas | `6.3/exemplo_dotenv.py` |
| 6.4 | [Exercícios do 6.4](../../APOSTILA.md) | Mudar a pergunta; comparar esforço e raciocínio; comparar modelos | Tabela de tokens e custos | `6.4/primeira_chamada.py`, `inspecionar_resposta.py`, `chamada_http_crua.ps1` |
| 6.5 | [Exercícios do 6.5](../../APOSTILA.md) | Mudar o sistema; prever a entrada de 20 turnos; limitar a memória | Prints do chat e a conta | `6.5/chat_terminal.py` |
| 6.6 | [Exercícios do 6.6](../../APOSTILA.md) | Medir latência; calcular tokens por segundo; chat com streaming | Tempos e o código do chat | `6.6/streaming.py`, `eventos.py` |
| 6.7 | [Exercícios do 6.7](../../APOSTILA.md) | Novo campo; classe para release; saída "não informada" | Código e saídas | `6.7/extrair_comunicado.py`, `extrair_json_cru.py` |
| 6.8 | [Exercícios do 6.8](../../APOSTILA.md) | Pergunta curta; margem líquida conferida; resumo estruturado de PDF | Saídas e conferência com o PDF | `6.8/ler_release.py`, `ler_imagem.py` |
| 6.9 | [Exercícios do 6.9](../../APOSTILA.md) | Custo com e sem cache; duas rodadas; 1 hora versus 5 minutos | Tabela de `usage` e contas | `6.9/cache_release.py` |
| 6.10 | [Exercícios do 6.10](../../APOSTILA.md) | Custo em lote; contar sentimentos; pedido inválido | Contas e saída do lote | `6.10/criar_lote.py`, `ler_lote.py` |
| 6.11 | [Exercícios do 6.11](../../APOSTILA.md) | Custos por modelo; novo teste; `--meta-mensal` | Saídas e código | `6.11/calculadora_custo.py`, `testes_calculadora.py`, `prompt_exemplo.txt` |
| 6.12 | [Exercícios do 6.12](../../APOSTILA.md) | Tabela de erros; probabilidade de falha total; log e fallback | Tabela, contas e código | `6.12/provocar_erros.py`, `chamada_robusta.py` |
| 6.13 | [Exercícios do 6.13](../../APOSTILA.md) | Perguntas ao Gemini; funções por provedor; comparação de três modelos | Código e tabela | `6.13/gemini_gratis.py` |

Cada pasta tem os scripts do capítulo, prontos para copiar para `~\cursos\api-claude`. Os scripts de 6.4 a 6.12 precisam da variável `ANTHROPIC_API_KEY` (6.2); o de 6.13, da `GEMINI_API_KEY`. A calculadora do 6.11 roda sem chave com `--offline`.

Projetos de portfólio deste módulo: [Projeto 2, chatbot de terminal](../../portfolio/02-chatbot-terminal.md) e [Projeto 3, resumidor financeiro](../../portfolio/03-resumidor-financeiro.md).
