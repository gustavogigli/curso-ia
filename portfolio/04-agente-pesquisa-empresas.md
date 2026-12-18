# Projeto 4. Agente de pesquisa de empresas com fontes e verificador

**Liberado após:** módulo 7 (capítulos 7.3, 7.17 a 7.19 e 7.21). **Tempo:** 8 a 12 horas. **Custo:** de US$ 0,50 a US$ 1,50 no desenvolvimento inteiro (5 a 12 execuções reais).

## O que você vai construir

Um programa de linha de comando em que você digita o código de uma empresa da B3 (`python agente.py WEGE3`) e recebe um relatório em Markdown com resumo, indicadores (margem líquida, crescimento da receita, dívida líquida sobre EBITDA, cobertura de juros), contexto macro (Selic e IPCA do Banco Central), lista de fontes e limites. O diferencial: **cada número tem origem rastreável** e um verificador reprova o relatório que contiver número inventado. O ponto de partida é a pasta `exercicios/m07/7.21/pesquisa_empresas/` do curso; o produto final é um repositório público próprio.

## O que isto mostra a um recrutador

- Que você sabe construir um agente com ferramentas reais (busca na web, calculadora segura, API do Banco Central) e controlar o loop: teto de custo, de passos e de buscas.
- Que você entende o limite da IA em finanças e projeta contra ele: registro de fonte, contas por ferramenta, verificador separado e conferência humana.
- Que você trata custo e segurança como parte do produto (o custo por empresa aparece na tela; o agente não tem ferramenta de envio de dados).
- Que você escreve um README que outra pessoa consegue seguir e que declara o que o projeto **não** garante.

## Custo estimado, com a conta

Uma execução típica com o `claude-haiku-5-5`: 8 passos com entradas de 3.000, 8.000, 12.000, 14.000, 15.000, 16.000, 17.000 e 18.000 tokens (soma 103.000), 3.200 tokens de saída e 5 buscas na web a US$ 0,01 cada (US$ 10 por 1.000 buscas):

$$
C = \frac{103.000 \times 0{,}10 + 3.200 \times 0{,}50}{1.000.000} + 5 \times 0{,}01 = 0{,}0119 + 0{,}05 = 0{,}062
$$

Cerca de US$ 0,06 por empresa, e até US$ 0,12 com mais buscas ou páginas longas. Para o desenvolvimento (cerca de 10 execuções reais): $`10 \times 0{,}10 = 1{,}00`$, ou **US$ 1,00**. Os testes sem chave não custam nada. Em produção do dia a dia, 40 empresas por mês custam cerca de US$ 4, dentro dos US$ 10 do curso (capítulo 7.19).

## Funcionalidades (do mínimo ao desejável)

| Nível | Funcionalidade | Capítulo de apoio |
| --- | --- | --- |
| Mínimo | Loop com busca na web, `registrar_dado`, `calculadora`, `serie_bcb` e `salvar_relatorio` | 7.3, 7.21 |
| Mínimo | Tetos: custo por execução, passos e buscas | 7.19, 7.21 |
| Mínimo | Testes sem chave com cliente falso | 7.21 |
| Bom | Verificador: seções, números rastreáveis, fontes que apareceram na busca, aviso legal | 7.21 |
| Bom | Conferência humana documentada no README (dois números conferidos por relatório publicado) | 7.21 |
| Bom | Eval de 5 empresas com intervalo de Wilson | 7.17 |
| Desejável | Busca restrita a domínios (`allowed_domains`: RI da empresa, CVM, B3) e comparação de custo e taxa de verificação | 7.18, 7.21 |
| Desejável | Teto mensal em arquivo (`gastos.jsonl`) | 7.19 |
| Desejável | Teste de prompt injection: página local com instrução falsa, e o resultado documentado | 7.18 |

## Passo a passo

1. Crie o repositório público `pesquisa-empresas` no GitHub, vazio (capítulo 2.5), e a pasta local, copiando os arquivos do curso:

```powershell
cd ~\cursos
mkdir pesquisa-empresas
Copy-Item ~\cursos\curso-ia\exercicios\m07\7.21\pesquisa_empresas\* pesquisa-empresas\ -Recurse
cd pesquisa-empresas
git init
git remote add origin https://github.com/<seu-usuario>/pesquisa-empresas.git
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Confira o `.gitignore` (deve ignorar `.venv/`, `.env`, `relatorios/`, `trajetorias/` e `gastos.jsonl`) e o `.env.example`, e faça o primeiro commit: `chore: estrutura inicial do projeto`.
3. Rode `python testes_sem_chave.py`. Tudo deve passar sem chave e sem rede. Commit: `test: testes sem chave do agente de pesquisa`.
4. Leia `agente.py`, `ferramentas.py` e `verificar.py` linha a linha (capítulo 7.21). Anote em 5 linhas o que cada arquivo faz; isso vira a seção "Como funciona" do README.
5. Com a chave configurada como variável de ambiente (capítulo 1.5), rode **uma** empresa grande (`python agente.py WEGE3`). Abra o relatório em `relatorios\`, abra duas URLs de `## Fontes` e confira dois números. Anote.
6. Escreva o eval: `tarefas.jsonl` com 5 empresas e, para cada, um indicador conferido à mão no site de RI. Rode e calcule a taxa de relatórios aprovados no verificador e o intervalo de Wilson (função do 7.17). Commit: `feat: eval de 5 empresas`.
7. Escolha **uma** melhoria da tabela (restringir domínios, teto mensal ou teste de injeção), meça antes e depois e registre o resultado no README (custo por empresa, taxa de verificação).
8. Escreva o README com o modelo abaixo, adicione `LICENSE` (capítulo 2.4) e um exemplo de relatório **de uma empresa fictícia** (gerado pelo teste) em `exemplos\`. Não publique relatórios de empresas reais como se fossem análise.
9. Teste do zero, como um desconhecido: clone o repositório em outra pasta, crie um `.venv` novo, rode os testes e uma empresa. Se algo falhar, o README está incompleto.

## Estrutura do repositório

```text
pesquisa-empresas/
  agente.py              # loop, tetos, custo, linha de comando
  ferramentas.py         # registrar_dado, calculadora, serie_bcb, salvar_relatorio
  verificar.py           # confere seções, números e fontes
  cliente_falso.py       # respostas roteirizadas para os testes
  testes_sem_chave.py    # roda tudo sem chave e sem rede
  tarefas.jsonl          # eval de empresas (seu)
  requirements.txt
  .env.example
  .gitignore
  README.md
  LICENSE
  exemplos/              # relatório de empresa fictícia
  relatorios/            # saída (ignorada pelo Git)
  trajetorias/           # logs de execução (ignorados pelo Git)
```

## README modelo

```markdown
# Agente de pesquisa de empresas

Agente que pesquisa uma empresa da B3 na web, registra cada número com a fonte e confere o relatório antes de entregá-lo.

## O problema
Montar uma ficha de empresa (margem, crescimento, alavancagem, cobertura de juros) leva 30 a 60 minutos à mão e é fácil copiar um número errado. O agente entrega a primeira versão em 1 a 2 minutos, por cerca de US$ 0,06 a US$ 0,12, e mostra de onde veio cada número.

## Como funciona
1. Busca o release mais recente na web (`web_search`, no máximo 5 buscas).
2. Registra cada número com a URL da fonte (`registrar_dado`).
3. Faz as contas na calculadora (sem `eval`) e consulta Selic e IPCA no Banco Central.
4. Salva um relatório em Markdown.
5. O verificador reprova números sem origem e fontes que a busca não encontrou.
Tetos: US$ 0,25 por execução, 14 passos, 5 buscas. Tecnologias: Python 3.14, SDK `anthropic`.

## Como rodar
(passo a passo testado no Windows: clonar, venv, pip install -r requirements.txt,
 criar ANTHROPIC_API_KEY pela tela de variáveis de ambiente, python testes_sem_chave.py, python agente.py WEGE3)
Custo estimado: US$ 0,06 a US$ 0,12 por empresa.

## O que o verificador não garante
Ele prova que o relatório é consistente com os dados registrados, não que a fonte esteja certa.
Confira dois números nas fontes de cada relatório que for usar. Não é recomendação de investimento.

## O que aprendi
(3 a 5 linhas: o custo real contra a estimativa, um relatório que o verificador reprovou, um erro da busca na web)
```

## Critérios de pronto

- [ ] Um desconhecido consegue rodar os testes e uma empresa seguindo só o README, no Windows.
- [ ] `python testes_sem_chave.py` passa sem chave e sem rede.
- [ ] Nenhuma chave no repositório: `git log -p | Select-String "sk-ant"` não mostra nada.
- [ ] Os três tetos (custo, passos, buscas) existem e há um teste para o de custo.
- [ ] O verificador reprova um relatório com número inventado (teste automatizado).
- [ ] O README declara o limite do verificador e traz o aviso de que não é recomendação de investimento.
- [ ] Pelo menos duas conferências manuais de números documentadas.
- [ ] Eval de 5 empresas com taxa e intervalo de Wilson no README.
- [ ] Pelo menos 8 commits no padrão Conventional Commits.

## Para ir além

- [Ferramenta de busca na web](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool)
- [Preços da API](https://platform.claude.com/docs/en/about-claude/pricing)
- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
