# Projeto 10. Projeto final livre

**Liberado após:** módulo 14 (capítulos 14.3, 14.4 e 14.7), mas você pode escolher o tema desde o módulo 9. **Tempo:** de 2 a 4 semanas, com 4 a 10 horas por semana (de 20 a 40 horas no total). **Custo:** até US$ 10 em API no projeto inteiro, com a conta abaixo.

## O que você vai construir

Um projeto **seu**: escolhido por você, com um problema de economia ou finanças que você acha interessante, medido com números e publicado num repositório público. Os nove projetos anteriores seguiram um roteiro; este não tem. O que o curso dá é o método: escolher com uma matriz, fechar o escopo, medir com evals, controlar custo e contar o que aconteceu num README honesto. Converse com o subagente `professor` (capítulo 14.7) para afinar a ideia e com o `corretor` para revisar o resultado.

## O que isto mostra a um recrutador

- Que você sabe **escolher e delimitar** um problema, que é a habilidade mais valorizada e a menos ensinada.
- Que você junta o que sabe de economia com IA: pergunta de pesquisa, dados públicos, medida e limite.
- Que você mede (evals, baseline, intervalo) em vez de só mostrar uma demonstração.
- Que você controla custo e riscos (privacidade, vazamento, "não é recomendação de investimento").
- Que você termina: repositório com README que outra pessoa consegue seguir.

## Como escolher (a matriz de decisão)

Liste de 3 a 5 ideias. Dê a cada uma uma nota de 1 a 5 em cinco critérios e some com os pesos. O peso maior vai para "dá para medir", porque projeto sem medida vira vitrine.

| Critério | Pergunta | Peso |
| --- | --- | --- |
| Interesse | Eu quero passar 30 horas nisto? | 2 |
| Dados | Os dados são públicos, gratuitos e eu consigo baixá-los hoje? | 2 |
| Medida | Eu sei dizer, com um número, se funcionou? | 3 |
| Escopo | Cabe em 2 a 4 semanas, sem depender de ninguém? | 3 |
| Diferencial | Usa o que eu sei de economia e não é o tutorial padrão? | 2 |

Pontuação máxima: $`5 \times (2+2+3+3+2) = 60`$. Exemplo com duas ideias hipotéticas:

| Critério (peso) | Ideia A: tom do Copom | Ideia B: "IA que prevê a bolsa" |
| --- | --- | --- |
| Interesse (2) | 5 → 10 | 5 → 10 |
| Dados (2) | 4 → 8 | 3 → 6 |
| Medida (3) | 4 → 12 | 2 → 6 |
| Escopo (3) | 4 → 12 | 2 → 6 |
| Diferencial (2) | 4 → 8 | 2 → 4 |
| **Total** | **50 de 60** | **32 de 60** |

A ideia B perde porque não tem medida clara (prever a bolsa fora da amostra é difícil, e um bom resultado costuma ser vazamento de informação, capítulo 14.3) e o escopo é aberto. Escolha a de maior nota; se empatar, a de maior "medida".

## Ideias ligadas a economia e finanças

Use como ponto de partida; adapte. Todas reaproveitam o que você já fez no curso.

| # | Ideia | Pergunta | Base no curso | Medida |
| --- | --- | --- | --- | --- |
| 1 | **Tom dos comunicados do Copom** | O tom classificado por LLM antecipa a direção da decisão seguinte da Selic? | 14.3, 8.11, projeto 6 | Acerto contra rótulos seus; comparação com um dicionário de palavras; intervalo de confiança |
| 2 | **Nota automática do IPCA** | Um agente consegue escrever a nota mensal do IPCA com todos os números **calculados por código**, e nunca pelo modelo? | 7.3, projeto 5 | Fração de números da nota que batem com os dados (meta: 100%) |
| 3 | **Indicadores a partir de demonstrações financeiras** | O LLM extrai receita, lucro e dívida de relatórios de companhias abertas, e o código calcula os indicadores? | 6.7, 6.8, projeto 3 | Erro de extração contra valores que você conferiu à mão em 20 empresas |
| 4 | **Nowcast de inflação com notícias** | Um índice de sentimento de notícias melhora a previsão de um modelo simples de inflação fora da amostra? (inspirado no BIS Working Paper 1294) | 11.5 (validação temporal), 14.3 | Erro de previsão (RMSE) com e sem o índice, com validação cruzada temporal |
| 5 | **Homo silicus brasileiro** | Um LLM com diferentes "personas" reproduz resultados de um experimento clássico (ultimato ou ditador)? Quão sensível é ao prompt? (inspirado no NBER 31122) | 5.2, 14.3 | Distribuição das ofertas contra a literatura; sensibilidade a variações do prompt |
| 6 | **Crédito com explicação auditável** | Um modelo clássico de inadimplência (módulo 11) com explicações em linguagem natural: o texto é fiel ao modelo? | 11.13, 9.1 | AUC do modelo; fidelidade da explicação medida com um eval |
| 7 | **Inventário de IA para um banco fictício** | Um questionário de governança (inventário, auditoria, privacidade) gerado e avaliado, ligado ao levantamento do Banco Central de 2026 (14.3)? | 9.4 a 9.6, 14.1 | Cobertura de um checklist que você define; revisão por outra pessoa |
| 8 | **Assistente de literatura em economia** | Um RAG sobre 30 artigos que você escolheu responde com citação correta? | 8.11, projeto 6 | Recall@5 e fidelidade contra 20 perguntas suas |

> [!WARNING]
> Se baixar artigos ou dados de terceiros, leia a licença e **não publique** arquivos que você não pode redistribuir: publique o código e uma lista de como baixar. Em ideias de investimento, escreva no README que é um estudo e não recomendação. Dados pessoais e de clientes ficam de fora (capítulo 9.6).

## Escopo: o cronograma de 2 a 4 semanas

| Semana | Entrega | Critério de saída |
| --- | --- | --- |
| 1 | Pergunta escrita em uma frase, matriz preenchida, repositório criado, dados baixados e uma amostra lida à mão | Você explica o projeto em 30 segundos e roda o código que baixa os dados |
| 2 | **Versão mínima**: o pipeline completo, feio, com uma única execução | Entrada vai, resultado volta; nenhum número ainda confiável |
| 3 | **Medição**: conjunto de teste, baseline simples e métrica; uma melhoria por vez | Tabela de resultados com a sua linha de base |
| 4 | Documentação, custo, limites, demonstração (print, GIF ou site) e revisão | Um desconhecido roda do zero seguindo o README |

Para fazer em **2 semanas**: junte a semana 1 com o começo da 2 (3 dias de escolha e dados) e a 3 com a 4. Corte funcionalidades, não a medição nem o README. Regra de ouro: se na metade do tempo você não tem a versão mínima, reduza o escopo pela metade.

## Custo estimado, com a conta

Exemplo para a ideia 1 (classificar tom): 150 documentos de 3.000 tokens, com a instrução de 150 tokens e saída de até 1.000 tokens por documento (o raciocínio conta como saída). Entrada total: $`150 \times 3.150 = 472.500`$ tokens; saída: $`150 \times 1.000 = 150.000`$.

$$
C_{\text{Haiku}} = \frac{472.500 \times 0{,}10 + 150.000 \times 0{,}50}{10^6} = 0{,}047 + 0{,}075 \approx 0{,}12
$$

Uma rodada completa com o Haiku 5.5 custa cerca de US$ 0,12. Com o Sonnet 5.5 (US$ 2 e US$ 10 por milhão), a mesma rodada custa $`(472.500 \times 2 + 150.000 \times 10)/10^6 = 2{,}45`$, ou US$ 2,45.

| Fase | Rodadas | Modelo | Custo |
| --- | --- | --- | --- |
| Desenvolvimento e ajuste do prompt | 15 | Haiku 5.5 | $`15 \times 0{,}12 = `$ US$ 1,80 |
| Medição (3 variações de prompt, 2 rodadas cada) | 6 | Haiku 5.5 | US$ 0,72 |
| Comparação final | 1 | Sonnet 5.5 | US$ 2,45 |
| **Total** | | | **US$ 4,97** |

Com a Batch API (50% de desconto, capítulos 6.10 e 9.7) nas rodadas que não precisam de resposta imediata, o total cai para perto de US$ 2,50. O teto do aluno é de US$ 10 por mês; confira o limite de gastos configurado no Console (capítulo 6.2) antes de começar.

## Funcionalidades (do mínimo ao desejável)

| Nível | Funcionalidade |
| --- | --- |
| Mínimo | Pergunta clara, dados reais públicos, pipeline que roda de ponta a ponta |
| Mínimo | **Baseline simples** (um dicionário de palavras, uma regressão, um chute) e uma métrica |
| Mínimo | Custo registrado (tokens e dólares) e `.env.example` sem segredos |
| Bom | Conjunto de teste feito por você, separado do que você usou para ajustar o prompt |
| Bom | Intervalo de confiança ou repetição da medida (como na seção "Mão na massa" do 14.3) |
| Bom | Seção "Limites" no README: o que o projeto **não** mostra |
| Desejável | Comparação entre dois modelos (por exemplo, Haiku 5.5 e Sonnet 5.5), com custo por acerto |
| Desejável | Demonstração publicada (Streamlit ou Gradio, capítulo 9.8) ou notebook |
| Desejável | Texto de uma página (post) com a conclusão e o que você faria a seguir |

## Passo a passo

1. **Escolha.** Preencha a matriz com 3 a 5 ideias, escolha a de maior nota e escreva a pergunta numa frase: "Será que ___ consegue ___, medido por ___?".
2. **Revise a ideia com o professor.** No Claude Code, na pasta do curso: `@agent-professor Critique minha ideia de projeto: [cole a pergunta e a medida]. Aponte riscos de escopo, de dados e de vazamento.`
3. **Crie o repositório** público com o nome da ideia (capítulo 2.5), clone em `~\cursos`, crie o ambiente e o `.gitignore` antes de qualquer outra coisa:

```powershell
cd ~\cursos
git clone https://github.com/<seu-usuario>/<nome-do-projeto>.git
cd <nome-do-projeto>
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
@(".venv/", ".env", "__pycache__/", "dados/", "saidas/") | Set-Content -Path .gitignore -Encoding ascii
Set-Content -Path .env.example -Value "ANTHROPIC_API_KEY=cole-sua-chave-aqui" -Encoding ascii
git add .gitignore .env.example
git commit -m "chore: ignora segredos, ambiente virtual e dados"
```

4. **Baixe os dados e leia 10 exemplos à mão.** Salve o script de download (não os dados) no repositório. Se a API do Banco Central for a fonte, o formato é o do capítulo 7.3.
5. **Versão mínima.** Faça tudo funcionar numa única execução, mesmo feia. Comite: `feat: pipeline minimo`.
6. **Conjunto de teste e baseline.** Monte de 20 a 50 casos rotulados por você, escreva o baseline e a métrica, e rode. Comite a tabela com a linha de base.
7. **Melhore uma coisa por vez, medindo cada uma.** Registre prompt, modelo, data, resultado e custo numa tabela (`resultados.md`). Mantenha só o que ajuda.
8. **Registre o erro mais instrutivo.** Um erro que você cometeu e como resolveu vai para a seção "O que aprendi".
9. **Documente e teste do zero.** Clone em outra pasta, crie um `.venv` novo, `pip install -r requirements.txt` (gere com `pip freeze`), siga o README. Corrija o que falhar.
10. **Peça revisão ao corretor.** `@agent-corretor` com os critérios de pronto abaixo; ajuste o que ele apontar.
11. **Publique**, adicione `LICENSE`, descrição e tópicos (guia do perfil), e fixe no perfil se estiver entre os seus seis melhores (capítulo 14.4).

## Estrutura do repositório

```text
nome-do-projeto/
  baixar_dados.py     # baixa os dados da fonte pública
  pipeline.py         # o processamento principal
  avaliar.py          # baseline, métrica e tabela de resultados
  resultados.md       # tabela de experimentos: prompt, modelo, resultado, custo
  casos_teste.csv     # o seu conjunto de teste rotulado
  requirements.txt
  .env.example        # nomes das variáveis, valores falsos
  .gitignore          # .venv, .env, __pycache__, dados, saidas
  README.md
  LICENSE
  dados/              # baixados pelo script (ignorados pelo Git)
```

## README modelo

```markdown
# Nome do projeto

Uma frase: o que ele faz, para quem e qual resultado mediu
(por exemplo: "classifica o tom de comunicados do Copom e acerta 80% de 40 casos,
contra 65% de um dicionário de palavras, a US$ 0,12 por rodada").

## O problema
A dor ou a pergunta, com um número.

## Como funciona
3 a 6 passos. Tecnologias. Modelo e data da execução.

## Resultados
Tabela: baseline, versão final, métrica, n de casos, intervalo, custo.

## Limites
O que este projeto não mostra (amostra pequena, período curto, vazamento possível).

## Como rodar
Passo a passo testado no Windows, do `git clone` ao resultado.
Custo estimado de API.

## O que aprendi
3 a 5 aprendizados concretos, incluindo um erro e como resolveu.

> Este projeto é um estudo. Não é recomendação de investimento.
```

## Critérios de pronto

- [ ] A pergunta cabe numa frase e está no README.
- [ ] Dados públicos, com fonte e licença citadas; nada pesado nem pessoal no repositório.
- [ ] Existe um baseline e uma métrica, e a tabela de resultados mostra os dois.
- [ ] O conjunto de teste foi montado por você e não foi usado para ajustar o prompt.
- [ ] Todo número do README foi medido por você e pode ser reproduzido (modelo, data e comando anotados).
- [ ] Custo registrado em dólares, com a conta, abaixo do orçamento escolhido.
- [ ] Seção "Limites" honesta.
- [ ] Nenhuma chave no repositório: `git log -p | Select-String "sk-ant"` não acha nada.
- [ ] Um desconhecido consegue rodar seguindo só o README, no Windows.
- [ ] Pelo menos 8 commits no padrão Conventional Commits (capítulo 2.8).
- [ ] README com as partes do [padrão do portfólio](README.md#o-readme-de-todo-projeto) mais "Resultados" e "Limites".
- [ ] Pontuado na tabela do capítulo 14.4 e, se estiver entre os seis melhores, fixado no perfil.
