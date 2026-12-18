---
name: analise-empresa
description: Analisa o release de resultados de uma empresa listada na B3 e produz um parecer de uma página com crescimento, margens, endividamento e riscos. Use quando o usuário pedir análise, resumo ou parecer de um release, balanço ou resultado trimestral.
argument-hint: "[arquivo do release]"
---

Analise o release indicado em $ARGUMENTS. Se nenhum arquivo for informado, pergunte qual usar.

## Passos

1. Leia o arquivo inteiro. Não use números de memória: todo número da análise precisa existir no arquivo.
2. Extraia, para o trimestre atual e para o mesmo trimestre do ano anterior: receita líquida, lucro líquido, EBITDA e dívida líquida. Anote o que faltar como "não informado".
3. Calcule, mostrando a conta: crescimento da receita (a/a), crescimento do lucro (a/a), margem líquida (lucro / receita) e dívida líquida / EBITDA anualizado (EBITDA do trimestre x 4).
4. Aponte até três riscos ou pontos de atenção que o próprio texto sugere (por exemplo, despesa financeira alta com a Selic elevada).
5. Escreva o parecer no formato de [checklist.md](checklist.md).

## Regras

- Valores em R$ milhões, uma casa decimal nos percentuais.
- Frases curtas. Sem recomendação de compra ou venda.
- Se uma conta não puder ser feita por falta de dado, diga qual dado falta.
