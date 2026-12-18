# Projeto 7. Sistema multiagente de análise de investimento

**Liberado após:** módulos 7 e 9 (capítulos 7.14, 7.17 a 7.19, 7.21 e 9.1 a 9.3). **Tempo:** 12 a 20 horas. **Custo:** de US$ 2 a US$ 4 no desenvolvimento inteiro (a comparação entre arquiteturas é o item mais caro).

## O que você vai construir

Um sistema em que uma tarefa ("analise a WEGE3 para um investidor de longo prazo") passa por quatro papéis: um **agente de fundamentos** (o agente de pesquisa do projeto 4), um **agente de macro** (Selic, IPCA e câmbio do Banco Central, pelo servidor do projeto 5 ou pela ferramenta `serie_bcb`), um **agente de risco** (o "advogado do diabo": procura o que pode dar errado e confere inconsistências) e um **redator** (junta tudo num relatório). O orquestrador é código Python comum (um workflow, capítulo 7.4). O ponto central do projeto **não é construir a equipe, é medir se ela vale a pena**: o mesmo conjunto de empresas roda também com **um único agente**, e o repositório mostra custo, tempo e qualidade lado a lado. Um resultado honesto de "a equipe não ajudou nesta tarefa" é uma entrega boa.

## O que isto mostra a um recrutador

- Que você sabe quando multiagente ajuda e quando atrapalha (capítulo 7.14), e que decide com medição, não com moda.
- Que você sabe avaliar um sistema de IA: eval com verificadores objetivos, intervalo de confiança e custo por acerto (capítulos 7.17 e 9.1 a 9.3).
- Que você controla custo e latência de um sistema com vários agentes (capítulo 7.19), com teto por execução e por mês.
- Que você projeta segurança em camadas num sistema em que um agente lê a saída do outro (capítulo 7.18).
- Que você escreve para quem decide: o README mostra uma recomendação com números.

## Custo estimado, com a conta

Uma análise com a equipe, estimando cada papel (Haiku 5.5, exceto o risco no Sonnet 5.5):

| Papel | Modelo | Entrada | Saída | Busca | Custo |
| --- | --- | --- | --- | --- | --- |
| Fundamentos (agente do projeto 4) | Haiku 5.5 | 103.000 (8 passos) | 3.200 | 5 | $`0{,}0103 + 0{,}0016 + 0{,}05 = 0{,}062`$ |
| Macro (3 passos, 3 séries) | Haiku 5.5 | 3.300 | 300 | 0 | $`0{,}00033 + 0{,}00015 = 0{,}0005`$ |
| Risco (1 chamada com o dossiê) | Sonnet 5.5 | 4.000 | 600 | 0 | $`0{,}008 + 0{,}006 = 0{,}014`$ |
| Redator (1 chamada) | Haiku 5.5 | 3.000 | 500 | 0 | $`0{,}0003 + 0{,}00025 = 0{,}00055`$ |
| **Total** | | | | | **cerca de US$ 0,077** |

O agente único, com as mesmas ferramentas e o mesmo prompt de fundamentos mais as instruções de macro, risco e redação, deve ficar perto de US$ 0,07 a US$ 0,10 (estimativa; **meça**). O custo da equipe é dominado pela busca na web e pelo agente de fundamentos: o resto soma menos de US$ 0,02. Isso é uma lição por si só: dividir o trabalho **não** muda onde o dinheiro vai.

Para o desenvolvimento: 10 empresas × 2 arquiteturas × US$ 0,09 $`\approx`$ **US$ 1,80** por rodada completa de comparação. Planeje 2 rodadas (antes e depois de uma melhoria): cerca de US$ 3,60. Para ficar no orçamento do mês (US$ 10 do curso), use o teto mensal do 7.19 e comece com 5 empresas.

## Funcionalidades (do mínimo ao desejável)

| Nível | Funcionalidade | Capítulo de apoio |
| --- | --- | --- |
| Mínimo | Orquestrador em código chamando 4 papéis, cada um com prompt de sistema e ferramentas próprios | 7.4, 7.14 |
| Mínimo | Versão com **1 agente** da mesma tarefa, para comparação | 7.14 |
| Mínimo | Custo, chamadas ao modelo e tempo registrados por execução e por papel | 7.19 |
| Mínimo | Testes sem chave com cliente falso | 7.14, 7.21 |
| Bom | Agente de fundamentos com `registrar_dado` e verificador de números (do projeto 4) | 7.21 |
| Bom | Passagem de dados entre papéis em **JSON com campos fixos** (não texto livre) | 7.14 |
| Bom | Eval de 10 empresas: verificadores objetivos, taxa de sucesso com intervalo de Wilson, custo por relatório aprovado | 7.17, 9.1 a 9.3 |
| Bom | Tetos por papel, por execução e por mês | 7.19 |
| Desejável | O agente de risco procura contradições entre fundamentos e macro, e o redator **tem de citá-las** | 7.14, 7.18 |
| Desejável | Teste de prompt injection: página com instrução falsa, medindo se ela contamina os outros papéis | 7.18, 9.4, 9.5 |
| Desejável | Roteamento de modelo por papel (Haiku, Sonnet) com comparação de custo e qualidade | 7.19 |

## Passo a passo

1. Crie o repositório público `multiagente-investimento` e a pasta local. Copie os arquivos do projeto 4 (`agente.py`, `ferramentas.py`, `verificar.py`) como biblioteca do papel de fundamentos e traga `cliente_falso.py`:

```powershell
cd ~\cursos
mkdir multiagente-investimento
cd multiagente-investimento
git init
git remote add origin https://github.com/<seu-usuario>/multiagente-investimento.git
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install anthropic
mkdir fundamentos
Copy-Item ~\cursos\pesquisa-empresas\agente.py, ~\cursos\pesquisa-empresas\ferramentas.py, ~\cursos\pesquisa-empresas\verificar.py, ~\cursos\pesquisa-empresas\cliente_falso.py fundamentos\
pip freeze > requirements.txt
```

2. Defina **primeiro o contrato de dados** entre os papéis, num arquivo `contratos.py`: o que o papel de fundamentos devolve (`dados`, `indicadores`, `fontes`), o que o de macro devolve (`selic`, `ipca_12m`, `data_da_leitura`) e o que o de risco devolve (`riscos`, `contradicoes`). Comece com dicionários com campos fixos; o módulo 10 mostra como transformar em classes tipadas.
3. Escreva o papel de macro (3 chamadas, só `serie_bcb` ou o servidor do projeto 5), o de risco (sem ferramentas, só lê os dois dossiês) e o redator (sem ferramentas). Cada um tem um prompt de sistema curto, **com objetivo, formato de saída e limites**, como a lição do artigo da Anthropic citado no 7.14.
4. Escreva o orquestrador `equipe.py`: chama os papéis na ordem, passa JSON, soma custo e tempo de cada um (`time.perf_counter()`) e trata falhas (um papel que falha não derruba tudo: o relatório diz o que faltou).
5. Escreva `um_agente.py`: o agente único com as mesmas ferramentas e instruções equivalentes.
6. Escreva os testes sem chave com cliente falso: o fluxo completo da equipe, o orquestrador lidando com um papel que falha, e o teto de custo.
7. Escreva o eval: `tarefas.jsonl` com 10 empresas (comece com 5). Verificadores objetivos: (a) o verificador de números do projeto 4 aprovou; (b) as cinco seções existem; (c) um indicador conferido por você bate; (d) o relatório cita o contexto macro com data. Meça para as duas arquiteturas: taxa de sucesso (Wilson), custo por relatório aprovado, chamadas ao modelo e tempo.
8. Analise: a equipe ganhou? Em quê (qualidade, tempo, robustez) e a que custo? Use a fórmula do 7.14 ($`P = p^n`$) para discutir erros em cadeia. Escreva a conclusão **com os números**, mesmo que seja "o agente único foi igual e 20% mais barato".
9. Escolha uma melhoria (JSON no lugar de texto livre, roteamento de modelo, instruções mais detalhadas aos papéis), meça antes e depois e registre.
10. Segurança: coloque uma página com instrução falsa no caminho do agente de fundamentos e veja se a saída contamina o risco e o redator. Aplique as defesas do 7.18 entre os papéis (marcar saída de um papel como dado para o seguinte) e meça.
11. README com o modelo abaixo, `LICENSE`, teste do zero em outra pasta e publicação.

## Estrutura do repositório

```text
multiagente-investimento/
  equipe.py              # orquestrador: fundamentos, macro, risco, redator
  um_agente.py           # a mesma tarefa com 1 agente
  contratos.py           # formato dos dados entre os papéis
  fundamentos/           # agente do projeto 4 (agente, ferramentas, verificar)
  macro.py
  risco.py
  redator.py
  avaliar.py             # eval das duas arquiteturas
  tarefas.jsonl
  testes_sem_chave.py
  resultados/            # JSON de cada rodada do eval (ignorado pelo Git, exceto o resumo)
  requirements.txt
  .gitignore
  README.md
  LICENSE
```

## README modelo

```markdown
# Equipe de agentes para análise de investimento

Quatro agentes (fundamentos, macro, risco e redator) e um orquestrador em código, comparados com um único agente na mesma tarefa.

## O problema
"Várias cabeças pensam melhor que uma" vale para IA? Antes de montar uma equipe de agentes, quero saber quanto ela custa, quanto demora e se o relatório sai melhor do que o de um agente só.

## Como funciona
1. O orquestrador chama o agente de fundamentos (busca na web, registro de fontes, contas na calculadora).
2. O agente de macro traz Selic, IPCA e câmbio do Banco Central.
3. O agente de risco procura contradições entre os dois.
4. O redator escreve o relatório citando as contradições.
5. O mesmo conjunto de 10 empresas roda também com 1 agente.
Tecnologias: Python 3.14, SDK `anthropic`.

## Resultados
| Arquitetura | Aprovados | IC 95% (Wilson) | Custo por relatório aprovado | Tempo médio | Chamadas |
| --- | --- | --- | --- | --- | --- |
| 1 agente | ?/10 | | US$ | s | |
| 4 papéis | ?/10 | | US$ | s | |
Conclusão: (uma frase com os números).

## Como rodar
(passo a passo testado no Windows; custo estimado de uma análise e da comparação completa)

## O que aprendi
(3 a 5 linhas: onde o erro em cadeia apareceu, o que o JSON fixo mudou, o que você faria diferente)

Não é recomendação de investimento.
```

## Critérios de pronto

- [ ] Um desconhecido roda os testes sem chave e uma análise seguindo só o README, no Windows.
- [ ] As duas arquiteturas rodam sobre as mesmas empresas e os mesmos verificadores.
- [ ] A tabela de resultados traz taxa com intervalo de Wilson, custo por relatório aprovado, tempo e chamadas.
- [ ] A conclusão do README cita números e admite o resultado, qualquer que seja.
- [ ] Os papéis trocam dados em formato fixo e um papel que falha não derruba a execução.
- [ ] Há teto de custo por execução e por mês, com teste.
- [ ] A passagem de dados entre papéis foi atacada com uma página maliciosa e o resultado está documentado.
- [ ] Nenhuma chave no repositório (`git log -p | Select-String "sk-ant"` vazio).
- [ ] README com o aviso "não é recomendação de investimento" e as quatro partes do padrão.
- [ ] Pelo menos 10 commits no padrão Conventional Commits.

## Para ir além

- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
