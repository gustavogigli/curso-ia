# Soluções comentadas do módulo 5

As respostas do modelo variam de uma execução para outra. O que importa é o raciocínio e as contas. Números de documentos foram lidos por leitor automático em 18/12/2026; confira no PDF.

## 5.1 Clareza

1. **Básico.** Exemplo: vago "Explique o que é spread bancário." Claro: "Sou estudante de economia (3º semestre). Explique spread bancário em até 150 palavras, com um exemplo numérico de empréstimo a 30% a.a. financiado a 14,5% a.a., e termine dizendo uma causa do spread no Brasil. Se não tiver certeza de um dado, diga." Diferença esperada: o claro traz número, limite e causa; o vago, definição genérica.
2. **Intermediário.** Troque "não invente números" por "use só números que estejam no documento; se faltar, escreva 'não consta'". Troque "não use jargão" por "use termos de um estudante do 3º semestre". Resultado: mesma ou melhor adesão, menos respostas defensivas.
3. **Desafio.** Notas sugeridas (0 a 2): v1 vago, 0 ou 1; v2 com objetivo, 1; v3 com formato, 2; v4 com "não consta", 2 e menos números inventados. Se a v4 não ficar melhor que a v3, registre: nem sempre mais instrução melhora.

## 5.2 Contexto, papel e sistema

1. Exemplo de papel: "Você é economista que explica indicadores a quem está começando; seu leitor tem 15 minutos e prefere exemplos com números brasileiros." Compare a pergunta "O que é IPCA?" com e sem papel: com papel, vêm exemplo e tom adequados.
2. Sistema para releases: papel (analista de renda variável), contexto fixo (releases têm DRE, balanço e notas), 3 regras com motivo (use só o documento porque o leitor confere; copie unidades originais porque conversões escondem erro; cite a página porque a planilha precisa de origem), formato (tabela) e "não consta".
3. Esperado: o prompt de 50 palavras já resolve a maioria; o de 400 palavras raramente melhora e pode piorar. Conclusão: corte regras que nunca falharam.

## 5.3 Exemplos

Gabarito das 5 frases do capítulo: 1 restritivo, 2 afrouxamento, 3 neutro, 4 restritivo, 5 afrouxamento.

1. Acurácia = acertos / 5. Se o zero-shot acertou 4, é 4/5 = 80%; se o few-shot acertou 5, é 100%.
2. Com 10 frases: acurácia = acertos / 10. Exemplo de tabela: zero-shot 7/10 = 70%, 1 exemplo 8/10 = 80%, 3 exemplos 9/10 = 90%. Com 10 casos, uma diferença de 1 acerto é ruído (veja o 5.9).
3. Exemplos: "Lucro líquido de R$ 2,4 bilhões no trimestre" vira `Lucro líquido;R$ 2,4 bilhões;trimestre`; "Margem EBITDA de 41,2%" vira `Margem EBITDA;41,2%;trimestre`; "Dívida líquida de R$ 32 milhões" vira `Dívida líquida;R$ 32 milhões;fim do período`. O formato (milhões, bilhões, percentual) deve diferir. Confira 6 frases suas.

## 5.4 Tags e formato

1. Separe `<instrucoes>` e `<documento>`; a resposta tende a ser mais precisa e mais fácil de conferir.
2. Tabela é fácil de ler; JSON, de consumir por programa; prosa, a mais difícil de conferir. O JSON deve abrir e fechar corretamente no VS Code.
3. Exemplo: lucro de R$ 2,40 bi contra R$ 2,00 bi: (2,40 - 2,00) / 2,00 x 100 = 20%. Receita de R$ 18,0 bi contra R$ 16,5 bi: (18,0 - 16,5) / 16,5 x 100 = 9,09%. Margem de 41,2% contra 38,0%: diferença de 3,2 pontos percentuais (não percentuais: é diferença de taxas).

## 5.5 Raciocínio

1. O valor exato é (1,06)(1,045) - 1 = 10,77%; a aproximação 6,00 + 4,50 = 10,50%.
2. (a) Deflacionar R$ 1.000 com IPCA acumulado de 40%: 1000 / 1,40 = R$ 714,29. (b) Juro real ex-post: Selic de 14% e IPCA de 5%: (1,14 / 1,05) - 1 = 8,57%. (c) Variação do lucro: da 5.4. Compare direto e com raciocínio; erros típicos são usar a aproximação ou multiplicar em vez de dividir.
3. VPL de fluxos 100, 100, 100, 100, 100 com taxa 10%: soma de 100 / 1,10^t para t de 1 a 5 = 90,91 + 82,64 + 75,13 + 68,30 + 62,09 = 379,07. Se houver custo inicial de 350, VPL = 29,07. Ao pedir "o que você não pode afirmar", o modelo deve citar a taxa de desconto como premissa e a incerteza dos fluxos.

## 5.6 Encadeamento

1. Siga as 3 etapas com o PDF do Focus de outra data. A tabela deve ter 8 linhas.
2. Prompt único tende a funcionar bem para tarefas assim; a cadeia dá a vantagem de poder conferir a etapa 1. Registre tempo e erros de cada caminho.
3. Exemplo de cadeia: (1) extrair indicadores dos dois releases em JSON, porta: números existem nos PDFs; modelo pequeno; (2) calcular variações trimestre contra trimestre, porta: recalcular à mão 2 valores; (3) identificar o que mais mudou, porta: citar trecho; (4) escrever parágrafo de 80 palavras para o gestor, porta: só números da etapa 2.

## 5.7 Documentos longos

1. Sem citação, a resposta é mais difícil de conferir; com citação, você usa Ctrl+F.
2. Taxa = citações achadas / citações totais. Exemplo: 5 de 6 é 83%. Investigue as que faltaram (quebra de linha ou paráfrase).
3. Use `<documentos>`, `<documento indice="1">` (ata 282) e `<documento indice="2">` (ata 283), cada um com `<fonte>`. Peça em até 5 linhas o que mudou no cenário externo, com pares de trechos.

## 5.8 Engenharia de contexto

1. Verifique se o resumo manteve decisões, números com fonte e dúvidas; marque o que faltou e refaça o pedido nomeando o que faltou.
2. 20 turnos de 1.500 tokens sem compactação: soma = 1500 x (20 x 21 / 2) = 1500 x 210 = 315.000 tokens. Com compactação no turno 8: turnos 1 a 8 = 1500 x (8 x 9 / 2) = 1500 x 36 = 54.000; turnos 9 a 20 são 12 turnos, cada um com 1.000 de resumo e 1500 x j (j = 1 a 12): 12 x 1000 + 1500 x (12 x 13 / 2) = 12.000 + 117.000 = 129.000; total 183.000. Economia: (315.000 - 183.000) / 315.000 = 41,9%. No Haiku 5.5: 315.000 x 0,10 / 10^6 = US$ 0,0315 contra US$ 0,0183.
3. Orçamento sugerido: sistema 400 tokens; 3 exemplos 200; 3 releases de 21.000 = 63.000 que **não** entram juntos (um subagente por empresa devolve 1.500 tokens de resumo cada = 4.500); tabela final 800. Janela do agente principal: 400 + 200 + 4.500 + 800 = 5.900 tokens, contra 63.000+ se tudo entrasse.

## 5.9 Testar prompts

1. Acurácia = acertos / 12 por versão. Exemplo: v1 8/12 = 66,7%, v2 10/12 = 83,3%, v3 11/12 = 91,7%.
2. Com 20 casos, para p = 0,85: EP = raiz(0,85 x 0,15 / 20) = raiz(0,006375) = 0,0798, cerca de 8 p.p.; intervalo de 95% aproximado: 85% mais ou menos 15,6 p.p. Com 6 reservados, a incerteza é ainda maior; por isso avalie nos reservados só uma vez, no final.
3. Exemplo: v1 acerta 7/10 (70%), v2 acerta 9/10 (90%). EP de v2 = raiz(0,9 x 0,1 / 10) = raiz(0,009) = 0,0949; 1,96 x 0,0949 = 0,186; intervalo de 71% a 100% (limite superior cortado). O intervalo de v1 (70% mais ou menos 28,4 p.p.) se sobrepõe: não dá para dizer que v2 supera v1 com 10 casos. Amplie o conjunto.

## 5.10 Biblioteca

1. Ficha 01: confira 7 linhas e as citações. Ficha 04: confira as medianas e recalcule 2 subtrações.
2. Compare as 3 execuções da ficha 03 e conte temas com "mudou" divergente. Mudança possível: definir "mudou" como "o número ou a frase-chave é diferente, não só a redação".
3. Ficha 05 sugerida: "Leitura do Relatório de Política Monetária do Banco Central". Siga o molde: quando usar, entradas, prompt, saída, 6 casos, critério, custo e riscos. Publique com `git push` (módulo 2).
