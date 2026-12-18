# Projeto 5. Servidor MCP com dados públicos do Banco Central

**Liberado após:** módulo 7 (capítulos 7.9 e 7.10). **Tempo:** 5 a 8 horas. **Custo:** zero de API (o servidor não chama modelo); o uso pelo Claude Code vem do seu plano.

## O que você vai construir

Um servidor MCP (Model Context Protocol) em Python que entrega séries do Sistema Gerenciador de Séries Temporais (SGS) do Banco Central a qualquer cliente MCP: o Claude Code, o seu agente do módulo 7 e outros. O ponto de partida é o `servidor_bcb.py` do capítulo 7.10 (ferramentas `listar_series_comuns`, `buscar_serie` e `ultimos_valores`, mais o prompt `analisar_serie`). O produto final é um repositório público com testes, documentação e instruções de instalação para Windows.

## O que isto mostra a um recrutador

- Que você entende o MCP além do "plugar": desenhou ferramentas com nomes, descrições e erros pensados para o modelo (capítulo 7.6).
- Que você escreve um servidor que **não quebra o protocolo** (nada de `print` na saída padrão no transporte stdio) e que trata falha de rede sem derrubar o cliente.
- Que você sabe testar sem internet (respostas salvas) e pelo protocolo real (cliente que abre o servidor como subprocesso).
- Que dados públicos de economia viram uma ferramenta reutilizável: uma entrega útil para qualquer time de finanças.

## Custo estimado, com a conta

O servidor só faz requisições HTTP à API pública do Banco Central, sem custo e sem chave. O custo de API aparece **só quando um agente seu usa o servidor**. Exemplo: uma pergunta ao agente do 7.3 trocando a ferramenta `serie_bcb` pela do servidor, com 3 chamadas ao modelo de 900, 1.100 e 1.250 tokens de entrada e 80, 60 e 90 de saída (Haiku 5.5):

$$
C = \frac{(900 + 1.100 + 1.250) \times 0{,}10 + (80 + 60 + 90) \times 0{,}50}{1.000.000} = \frac{325 + 115}{1.000.000} = 0{,}00044
$$

Cerca de US$ 0,0004 por pergunta. Para o desenvolvimento: zero com os testes locais; menos de US$ 0,05 se você testar com o agente real 100 vezes. Usar o servidor pelo Claude Code não gasta API: usa o seu plano.

## Funcionalidades (do mínimo ao desejável)

| Nível | Funcionalidade | Capítulo de apoio |
| --- | --- | --- |
| Mínimo | Ferramentas `listar_series_comuns`, `buscar_serie` e `ultimos_valores` funcionando por stdio | 7.10 |
| Mínimo | Datas validadas (`dd/mm/aaaa`) e erros em texto claro para o modelo | 7.6, 7.10 |
| Mínimo | Teste sem rede com resposta salva e teste pelo protocolo real | 7.10 |
| Bom | Resumo de séries longas (máximo de pontos) para não encher o contexto | 7.8, 7.10 |
| Bom | Ferramenta nova: IPCA acumulado em 12 meses (composição das variações mensais da série 433) | 7.10 |
| Bom | Prompt MCP `analisar_serie` e um recurso com o catálogo de séries | 7.9, 7.10 |
| Desejável | Cache local simples com prazo (para não repetir a mesma consulta em 10 minutos) | 7.19 |
| Desejável | Série nova à sua escolha (câmbio, IBC-Br, Selic efetiva) com teste | 7.10 |
| Desejável | Registro do servidor no Claude Code com `claude mcp add` documentado no README | 7.9, 7.10 |

## Passo a passo

1. Crie o repositório público `servidor-mcp-bcb` no GitHub, vazio, e a pasta local; copie os arquivos de `exercicios/m07/7.10/` (`servidor_bcb.py`, `cliente_teste.py`, `teste_sem_rede.py`):

```powershell
cd ~\cursos
mkdir servidor-mcp-bcb
Copy-Item ~\cursos\curso-ia\exercicios\m07\7.10\*.py servidor-mcp-bcb\
cd servidor-mcp-bcb
git init
git remote add origin https://github.com/<seu-usuario>/servidor-mcp-bcb.git
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install mcp
pip freeze > requirements.txt
```

2. Crie o `.gitignore` (`.venv/`, `__pycache__/`) e comite: `chore: estrutura inicial`.
3. Rode `python teste_sem_rede.py` e `python cliente_teste.py` (capítulo 7.10). Commit: `test: testes locais do servidor`.
4. Adicione a ferramenta do IPCA acumulado em 12 meses: busque os últimos 12 pontos da série 433, componha $`(\prod (1 + i_m/100) - 1) \times 100`$ e devolva o resultado **com os 12 valores usados** (o modelo e você conseguem conferir). Escreva o teste com uma resposta salva e o resultado calculado à mão. Commit: `feat: ipca acumulado em 12 meses`.
5. Revise **as descrições** das ferramentas com o critério do 7.6: o nome diz o que faz? A descrição diz quando usar e quando **não** usar? O erro diz o que corrigir? Reescreva uma e meça com 5 perguntas no agente real se ele escolhe melhor a ferramenta. Registre no README.
6. Confira que o servidor **nunca** escreve na saída padrão fora do protocolo (nenhum `print`); use `logging` para `stderr` quando precisar depurar.
7. Registre no Claude Code (caminho do Python do seu `.venv`):

```powershell
claude mcp add --scope user bcb -- $HOME\cursos\servidor-mcp-bcb\.venv\Scripts\python.exe $HOME\cursos\servidor-mcp-bcb\servidor_bcb.py
claude mcp list
```

Confira que aparece `bcb` conectado e peça ao Claude Code: "use o servidor bcb para dizer a meta da Selic em 31/12/2024". **Confira no seu Windows** a saída exata dos comandos.
8. Escreva o README com o modelo abaixo, adicione `LICENSE` e publique. Inclua um print ou transcrição de uma pergunta respondida pelo Claude Code com o servidor.
9. Teste do zero: clone em outra pasta, crie um `.venv` novo, `pip install -r requirements.txt`, rode os testes e registre o servidor.

## Estrutura do repositório

```text
servidor-mcp-bcb/
  servidor_bcb.py        # o servidor MCP
  cliente_teste.py       # cliente que abre o servidor por stdio
  teste_sem_rede.py      # testes com respostas salvas
  requirements.txt
  .gitignore
  README.md
  LICENSE
```

## README modelo

```markdown
# Servidor MCP do Banco Central

Servidor MCP que dá a qualquer agente acesso às séries do SGS: Selic, IPCA, câmbio e outras.

## O problema
Todo agente de economia reescreve a mesma ferramenta para buscar séries do Banco Central, com os mesmos erros de data e de tamanho de resposta. Um servidor MCP escreve isso uma vez e qualquer cliente usa.

## Como funciona
1. O cliente MCP (Claude Code ou seu agente) abre o servidor por stdio.
2. Lista as ferramentas: `listar_series_comuns`, `buscar_serie`, `ultimos_valores` (e as suas).
3. O servidor consulta `api.bcb.gov.br`, valida datas, resume séries longas e devolve texto curto.
Tecnologias: Python 3.14, SDK `mcp`.

## Como rodar
(passo a passo testado no Windows: venv, pip install -r requirements.txt, testes, claude mcp add)
Custo: zero de API.

## O que aprendi
(3 a 5 linhas: o que mudou quando você reescreveu uma descrição de ferramenta, o erro do `print` na saída padrão, uma limitação da API do SGS)
```

## Critérios de pronto

- [ ] Um desconhecido registra o servidor no Claude Code seguindo só o README, no Windows.
- [ ] Os testes sem rede e pelo protocolo passam.
- [ ] Nenhum `print` na saída padrão do servidor.
- [ ] Datas inválidas e série inexistente devolvem erro em texto claro, sem derrubar o servidor.
- [ ] Séries longas são resumidas (limite de pontos documentado).
- [ ] A ferramenta do IPCA acumulado tem teste com resultado conferido à mão.
- [ ] As descrições das ferramentas foram revisadas e a mudança foi medida.
- [ ] README com as quatro partes do padrão e `LICENSE`.
- [ ] Pelo menos 6 commits no padrão Conventional Commits.

## Para ir além

- [Model Context Protocol](https://modelcontextprotocol.io/)
- [Claude Code com MCP](https://code.claude.com/docs/en/mcp)
- [Sistema Gerenciador de Séries Temporais do Banco Central](https://www3.bcb.gov.br/sgspub/)
