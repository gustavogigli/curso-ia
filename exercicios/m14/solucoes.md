# Soluções comentadas do módulo 14

Tente antes de ler. Os números dependem das datas e fontes do capítulo (18/12/2026); se você refizer a pesquisa, os seus valores podem diferir, e isso é esperado.

## 14.1 Tendências atuais

**Básico.** Preço em 6 meses com fator $`f = 13`$ por ano: $`c = 5 / 13^{0{,}5} = 5 / 3{,}606 = `$ US$ 1,39. Meio ano de queda a 13x por ano tira cerca de 72% do preço (1,39/5 = 0,277).

**Intermediário.** Fator anual $`2^{12/T}`$:

| Doubling $`T`$ | Fator anual |
| --- | --- |
| 2,08 meses (limite inferior) | $`2^{5{,}77} = 54{,}5`$ |
| 3,61 meses (ponto central) | $`2^{3{,}32} = 10{,}0`$ (10,1 com 3,6) |
| 4,94 meses (limite superior) | $`2^{2{,}43} = 5{,}4`$ |

O intervalo vai de 5 a 55 vezes por ano: a incerteza é de uma ordem de grandeza. Dizer "10x por ano" sem o intervalo passa uma precisão que a medida não tem.

**Desafio.** Critérios de uma boa nota: cinco afirmações, cada uma com número, quem mediu, data e link aberto por você; ao menos uma sobre preço, uma sobre regulação e uma sobre capacidade; uma seção "o que não consegui confirmar". Use o professor para criticar, e o `atualizador` para checar os links.

## 14.2 Onde acompanhar novidades

**Básico.** $`400 \times 4 = 1.600`$ s, ou 26 min 40 s. Com 25 títulos, $`25 \times 4 = 100`$ s, ou 1 min 40 s.

**Intermediário.** Exemplo de funil com orçamento de 25 minutos: 40 títulos × 5 s = 3 min 20 s; 8 resumos × 60 s = 8 min; 3 figuras e conclusões × 3 min = 9 min. Total 20 min 20 s; sobram 4 min 40 s para anotar. Qualquer funil que feche em 25 minutos ou menos serve.

**Desafio.** A ficha de 8 linhas: quem (autores e instituição), quando, dados, método, resultado, limite, status (publicado, preprint, retirado) e se você confiaria, com a razão. Confira o status na página do arXiv ou do periódico.

## 14.3 IA em economia e finanças

**Básico.** Razão de custo: $`500.000 / 1.500 = 333`$. Razão de tempo: 6 meses ≈ 180 dias contra 5 dias: $`180/5 = 36`$. "Embedding mais modelo clássico": usar a IA só para transformar cada descrição de produto em um vetor de significado (embedding) e treinar um classificador clássico (como a regressão logística do módulo 11) nesses vetores, sem pedir ao LLM a classificação de cada item.

**Intermediário.** Com 20 trechos e, por exemplo, 17 acertos: $`\hat p = 0{,}85`$; $`EP = \sqrt{0{,}85 \times 0{,}15/20} = 0{,}080`$; intervalo de 95% aproximado: $`0{,}85 \pm 1{,}96 \times 0{,}080`$, de 69% a 100% (o limite superior passa de 100% e se trunca). Com 8 trechos o erro-padrão era 11,7 pontos; com 20 cai para 8,0 pontos: quadruplicar $`n`$ só divide o erro por 2.

**Desafio.** Uma boa resposta traz: (a) período de teste posterior ao corte de conhecimento do modelo, ou anonimização de datas e nomes; (b) o modelo, com ID fixo, e a data da execução; (c) baseline, como um dicionário de palavras de tom ou "repetir a decisão anterior"; (d) métrica, como acerto de direção (alta, manutenção, queda) com intervalo; (e) o prompt congelado antes de ver o teste; (f) a ameaça "poucas reuniões por ano": com cerca de 8 reuniões por ano, 5 anos dão 40 casos, e o intervalo é largo.

## 14.4 Portfólio e perfil do GitHub

**Básico.** Formato: "o que + número + custo". Exemplo: "Chatbot de terminal com Claude Haiku 5.5: uma conversa de 10 turnos custa cerca de US$ 0,003 e se recupera de falhas da API com novas tentativas." Troque pelos seus números medidos.

**Intermediário.** Exemplo de tese: "Construo ferramentas de IA para análise econômica brasileira, medidas com evals e custo controlado." Cada projeto fixado deve mapear a uma competência da tabela do capítulo; um projeto que não se encaixa na tese sai dos fixados.

**Desafio.** Compare a frase do recrutador com a sua tese. Se divergirem, o seu perfil não está comunicando a tese: reescreva a bio e a primeira linha do README de perfil.

## 14.5 Como falar de IA em entrevista

**Básico.** Meta: 10 das 18 respostas em até 2 minutos. Para as que passaram, aplique SAR+N e corte para 150 palavras.

**Intermediário.** Entrada: $`40.000 \times 5.000 = 200`$ milhões de tokens a US$ 0,10 = US$ 20,00. Saída: $`40.000 \times 300 = 12`$ milhões a US$ 0,50 = US$ 6,00. Total US$ 26,00; com Batch (50%), US$ 13,00. A saída real pode passar da estimativa porque os modelos 5.5 raciocinam antes de responder e esses tokens contam como saída; por isso se dá uma faixa, não um valor único.

**Desafio.** Compare as três listas de "3 pontos a melhorar". Se um ponto se repete nas três, vire-o numa meta do plano (14.7). Se o Claude elogiar tudo, reforce a rubrica no prompt.

## 14.6 Carreiras

**Básico.** Se os valores forem mensais: Analista de BI Júnior, $`7.000 \times 12 = 84.000`$; Engenheiro(a) de IA, $`25.000 \times 12 = 300.000`$. Razão: $`25.000/7.000 = 3{,}57`$. O engenheiro de IA tem mediana cerca de 3,6 vezes maior, mas é um cargo de experiência, não de entrada. Confirme na fonte se os valores são mensais.

**Intermediário.** Rode `py compara_vagas.py vagas.csv minhas_habilidades.txt` com as suas 5 vagas. A saída lista as habilidades por frequência; as três primeiras que aparecem com `NAO` são as suas lacunas prioritárias.

**Desafio.** Um bom plano de uma página: 3 vagas-alvo com link, 3 lacunas com horas estimadas, 3 projetos do portfólio que provam o resto e uma meta de 12 meses com prova.

## 14.7 Plano de estudo

**Básico.** Exemplo com 40 semanas a 4 h e 12 semanas a 10 h: $`160 + 120 = 280`$ h. Divisão: construir $`0{,}60 \times 280 = 168`$ h; lacunas $`56`$ h; leitura $`28`$ h; revisão $`28`$ h.

**Intermediário.** Tarefas da meta de 3 meses (exemplo): projeto mínimo 25 h; SQL básico 8 h; perfil 4 h; leitura 13 semanas × 0,5 h = 6,5 h; total 43,5 h. No semestre, 13 semanas × 4 h = 52 h: cabe com 8,5 h de folga. Se não couber, corte a lacuna técnica para o mês seguinte, não o projeto.

**Desafio.** Compare o plano com o realizado: horas planejadas e feitas, metas cumpridas e o que mudou na estimativa por tarefa. A razão realizado/planejado (por exemplo, 1,4) é a sua régua de otimismo para o próximo plano.
