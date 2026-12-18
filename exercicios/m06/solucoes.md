# Soluções comentadas do módulo 6

Os valores de tokens e de custo dependem da execução; os números aqui são ilustrativos quando assim indicado. As contas foram feitas com os preços de 18/12/2026 (Haiku 5.5: US$ 0,10 de entrada e US$ 0,50 de saída por milhão de tokens; Sonnet 5.5: US$ 2 e US$ 10; Opus 5.5: US$ 4 e US$ 20).

## 6.1 O que é uma API

**Básico.** Com a série 432 (meta da Selic):

```powershell
Invoke-RestMethod "https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/5?formato=json"
```

Vêm 5 linhas com `data` e `valor`; o último é o valor mais recente. Com `formato=csv` a resposta é texto simples com colunas separadas por ponto e vírgula, e o `Invoke-RestMethod` não a converte em objetos: o JSON é mais cômodo para programas.

**Intermediário.** Mesmo laço do passo 3, com `ultimos/12`. O IBGE divulga o acumulado em 12 meses com o índice de número-índice (mais casas decimais); a diferença pequena (da ordem de 0,01 a 0,05 ponto percentual) vem do arredondamento dos valores mensais a duas casas.

**Desafio.** A requisição:

```text
POST https://api.anthropic.com/v1/messages
x-api-key: sk-ant-...
anthropic-version: 2026-10-21
content-type: application/json

{"model": "claude-haiku-5-5", "max_tokens": 1024,
 "messages": [{"role": "user", "content": "Resuma a decisão do Copom em uma frase"}]}
```

Três campos da resposta: `content` (blocos; o texto fica no bloco `text`), `stop_reason` (por que parou) e `usage` (tokens, ou seja, o custo).

## 6.2 Conta, créditos, limite e chave

**Básico.** $`(1000 \times 0{,}10 + 300 \times 0{,}50)/10^6 = 250/10^6 = 0{,}00025`$ por chamada. Em US$ 10: $`10/0{,}00025 = 40.000`$ chamadas.

**Intermediário.** 5.000 por semana, 4 semanas: 20.000 chamadas. Haiku: $`(3000 \times 0{,}10 + 400 \times 0{,}50)/10^6 = 0{,}0005`$ por chamada, ou US$ 10 no mês. Sonnet: $`(3000 \times 2 + 400 \times 10)/10^6 = 0{,}01`$ por chamada, ou US$ 200. Só o Haiku cabe no teto de US$ 20 (e fica exatamente na meta de US$ 10).

**Desafio.** Resposta pessoal. Esperado: ao revogar, a chave sai da lista de ativas (ou muda de estado), e uma chamada com ela passa a retornar `401`. Teste (se quiser): `python -c "import anthropic; anthropic.Anthropic(api_key='<chave revogada>').messages.create(model='claude-haiku-5-5', max_tokens=5, messages=[{'role':'user','content':'a'}])"` e veja o `AuthenticationError`.

## 6.3 Segurança da chave

**Básico.**

```powershell
Set-Content -Path .env -Value "ANTHROPIC_API_KEY=sk-ant-falsa1`nGEMINI_API_KEY=falsa2" -Encoding ascii
git check-ignore -v .env
```

O `.env.example` pode ser comitado porque só tem nomes e valores falsos: serve de modelo sem expor segredo.

**Intermediário.** Depois de `git add .env` e `git commit`, recriar o `.gitignore` **não** protege: o arquivo já é rastreado, e `git status` não mostra mudanças nele a menos que seja alterado. Correção: `git rm --cached .env` (tira do controle, mantém o arquivo no disco) e novo commit. Num caso real, o passo 1 é **revogar a chave no Console**, porque o commit antigo continua no histórico.

**Desafio.** Runbook: (1) revogar a chave no Console, em API keys; (2) criar chave nova e atualizar a variável de ambiente; (3) conferir Usage; (4) `git rm --cached` e novo commit; (5) se a chave foi publicada, assumir que foi usada e registrar o incidente. Dano máximo: com o limite de US$ 10 e o limite de saída de 400.000 tokens/min do nível Start: $`400.000 \times 0{,}50/10^6 = 0{,}20`$ por minuto, e o teto de US$ 10 é atingido em 50 minutos. Dano máximo: US$ 10.

## 6.4 Primeira chamada

**Básico.** Estimativa: ~30 tokens de entrada e ~250 de saída: $`(30 \times 0{,}10 + 250 \times 0{,}50)/10^6 \approx 0{,}00013`$. O valor impresso deve ficar na mesma ordem de grandeza (0,0001 a 0,0003).

**Intermediário.** Acrescente `output_config={"effort": "low"}` e, em outra rodada, `thinking={"type": "disabled"}`, ambos como argumentos do `create`. Esperado (ilustrativo): padrão ~250 tokens de saída; `low` ~170; desligado ~130, porque o raciocínio deixa de ser gerado. A queda de custo é proporcional aos tokens de saída: de 0,000128 para ~0,000065 (cerca de metade). Perguntas que exigem várias etapas (cálculos de Economia, comparar cenários) pedem raciocínio: desligá-lo aumenta o risco de erro.

**Desafio.** Mesmo pedido, com 28 tokens de entrada e 250 de saída: Haiku $`0{,}000128`$; Sonnet $`(28 \times 2 + 250 \times 10)/10^6 = 0{,}00256`$ (20 vezes); Opus $`(28 \times 4 + 250 \times 20)/10^6 = 0{,}0051`$ (40 vezes). Para uma pergunta definicional como a Selic, as três respostas costumam ser equivalentes: não vale pagar mais. Para raciocínio difícil, pode valer. A nota de qualidade é sua.

## 6.5 Conversas

**Básico.** Resposta em tópicos curtos: como o prompt de sistema manda "só com tópicos", o formato muda sem tocar na pergunta. Conteúdo esperado: preço do título prefixado cai quando a Selic sobe (taxa de desconto maior, valor presente menor).

**Intermediário.** $`E_{total} = 20 \times 120 + 60 \times 210 + 180 \times 190 = 2.400 + 12.600 + 34.200 = 49.200`$ tokens. Na prática, a soma impressa difere (tokens reais de PT, raciocínio não devolvido ao histórico quando omitido, tamanho real das respostas): uma diferença de 10 a 30% é comum. O ponto é a ordem de grandeza e o crescimento quadrático.

**Desafio.** Troque `messages=historico` por `messages=historico[-5:]`. O fatiamento `[-5:]` pega os 5 últimos itens; como o histórico acaba numa mensagem do usuário na hora da chamada, 5 (ímpar) mantém o primeiro item como `user`. Com `[-6:]` o primeiro item seria `assistant` e a API recusaria. O custo por turno deixa de crescer depois de 5 mensagens. O que se perde: tudo que foi dito antes (por exemplo o tema da conversa). Melhor: manter um resumo (pedir ao modelo que resuma as mensagens antigas e enviá-lo como primeira mensagem) ou usar cache (6.9).

## 6.6 Streaming

**Básico.** Resultado pessoal. Esperado: a primeira palavra varia entre ~0,5 e ~2 s; o total, de 3 a 8 s para um parágrafo.

**Intermediário.** Com `max_tokens=4096` e pedido de 600 palavras (~900 tokens de texto mais raciocínio), $`v = n_{saida}/(t_{total} - t_0)`$. Exemplo ilustrativo: 1.100 tokens, 9,0 s totais, 1,2 s até a primeira palavra: $`v = 1.100/7{,}8 \approx 141`$ tokens/s. Custo: $`1.100 \times 0{,}50/10^6 + \text{entrada} \approx 0{,}00055`$.

**Desafio.** Dentro do laço do chat:

```python
with client.messages.stream(
    model="claude-haiku-5-5", max_tokens=2048, system=SISTEMA, messages=historico
) as stream:
    for pedaco in stream.text_stream:
        print(pedaco, end="", flush=True)
    mensagem = stream.get_final_message()
historico.append({"role": "assistant", "content": mensagem.content})
uso = mensagem.usage
```

O custo por turno é o mesmo do modo sem streaming.

## 6.7 Saída estruturada

**Básico.** Acrescente `ipca_esperado: float` à classe `DecisaoCopom` e uma frase como "As expectativas de IPCA para o ano ficaram em 4,5%." ao texto. `parsed_output.ipca_esperado` deve valer `4.5`.

**Intermediário.**

```python
from pydantic import BaseModel

class ResumoRelease(BaseModel):
    empresa: str
    trimestre: str
    receita_liquida_milhoes: float
    lucro_liquido_milhoes: float

r = resposta.parsed_output
assert r.lucro_liquido_milhoes <= r.receita_liquida_milhoes, "lucro maior que a receita"
```

**Desafio.** Num texto sem decisão, com o molde original o modelo é forçado a escolher uma opção (risco de inventar). Com `Literal["alta", "manutencao", "corte", "nao_informada"]`, ele pode dizer a verdade. Dar saída honesta reduz alucinação porque remove a pressão de preencher o molde com algo.

## 6.8 Visão

**Básico.** Pergunta curta ("só o número e a página"): a entrada (o PDF inteiro) é a mesma, então o custo cai pouco; o que muda é a saída (menos tokens).

**Intermediário.** $`1.650{,}5/10.271{,}5 = 0{,}1607`$, margem líquida de 16,07%. Margem EBITDA: $`2.275{,}5/10.271{,}5 = 0{,}2215`$, ou 22,2%, igual ao release. Se o modelo errar, a causa típica é misturar lucro líquido com lucro operacional ou ler a coluna do ano anterior.

**Desafio.** Esqueleto:

```python
from pydantic import BaseModel

class ResumoTrimestre(BaseModel):
    empresa: str
    trimestre: str
    receita_liquida_milhoes: float
    lucro_liquido_milhoes: float
    ebitda_milhoes: float
    margem_ebitda_pct: float
    riscos: list[str]
```

Envie o PDF no `content` (como no `ler_release.py`) e chame `client.messages.parse(..., output_format=ResumoTrimestre)`. Validação: `0 < margem_ebitda_pct < 100` e `lucro < receita`.

## 6.9 Prompt caching

**Básico.** $`P = 30.000`$, $`n = 5`$. Sem cache: $`30.000 \times 5 \times 0{,}10/10^6 = 0{,}015`$. Com cache: $`30.000 \times (1{,}25 + 0{,}10 \times 4) \times 0{,}10/10^6 = 30.000 \times 1{,}65 \times 0{,}10/10^6 = 0{,}00495`$. Economia: $`1 - 1{,}65/5 = 67\%`$.

**Intermediário.** Na primeira rodada: pergunta 1 com `escrita` grande e `leitura` 0; perguntas 2 e 3 com `leitura` grande. Na segunda rodada (dentro de 5 minutos): as 3 perguntas com `leitura`, porque o cache do PDF ainda existe e foi renovado a cada acerto. A pergunta 1 da segunda rodada custa menos porque lê (0,1x) em vez de escrever (1,25x).

**Desafio.** Com chamadas a cada 10 minutos, o TTL de 5 minutos expira entre elas: cada chamada escreve de novo. $`n`$ chamadas com TTL de 5 min: $`1{,}25 n`$. Com TTL de 1 hora (escrita 2x, leituras 0,1x, e todas as chamadas dentro de 60 minutos): $`2 + 0{,}1(n - 1)`$. Para $`n = 2`$: 2,1 contra 2,5, já compensa. Para $`n = 1`$: 2 contra 1,25, não compensa. Resposta: a partir de 2 chamadas (e até ~6 chamadas na janela de 1 hora).

## 6.10 Batch

**Básico.** Normal: $`20.000 \times 156/10^6 = 3{,}12`$. Lote: $`20.000 \times 78/10^6 = 1{,}56`$. Economia: US$ 1,56.

**Intermediário.**

```python
contagem = {"positivo": 0, "negativo": 0, "neutro": 0}
# dentro do laço, no caso succeeded:
palavra = texto.lower().strip(" .")
if palavra in contagem:
    contagem[palavra] += 1
# no fim:
total = sum(contagem.values())
for chave, valor in contagem.items():
    print(chave, f"{100 * valor / total:.0f}%")
```

**Desafio.** Um pedido com `max_tokens=0` é rejeitado: no resultado aparece `errored` com `invalid_request_error`. Os outros são `succeeded`. Corrija o parâmetro e crie um novo lote só com esse pedido.

## 6.11 Calculadora

**Básico.** `python calculadora_custo.py --tokens 3000 --saida 400 --chamadas 200 --modelo haiku` (e `sonnet`, `opus`). Haiku: US$ 0,10. Sonnet: US$ 2,00. Opus: US$ 4,00. Passam de US$ 1: Sonnet e Opus.

**Intermediário.** Acrescente ao fim de `testes_calculadora.py`, antes do `print`:

```python
assert quase(custo_chamada("opus", 4000, 1000), 0.036)
```

**Desafio.** Dentro de `principal()`, depois do cálculo:

```python
parser.add_argument("--meta-mensal", type=float, help="orçamento em US$")
# (adicione a linha acima junto dos outros add_argument, antes de parse_args)
# depois do cálculo de 'total':
if args.meta_mensal is not None:
    custo_medio = total / args.chamadas
    maximo = int(args.meta_mensal / custo_medio)
    if total > args.meta_mensal:
        print(f"AVISO: passa da meta de US$ {args.meta_mensal:.2f}")
    print(f"cabem cerca de {maximo} chamadas na meta")
```

Com 8.000 tokens de entrada e 500 de saída: Haiku, US$ 0,00105 por chamada, cabem 9.523 chamadas em US$ 10; Sonnet, US$ 0,021 por chamada, cabem 476.

## 6.12 Erros

**Básico.**

| Erro | Repetir? | O que fazer |
| --- | --- | --- |
| 401 | Não | Corrigir a chave |
| 429 de velocidade | Sim, esperando `retry-after` | Reduzir o ritmo |
| 429 de limite de gastos | Não | Conferir o Usage; subir o limite se fizer sentido |
| 529 | Sim, com espera crescente | Considerar o lote |

**Intermediário.** $`0{,}3^1 = 30\%`$; $`0{,}3^3 = 2{,}7\%`$; $`0{,}3^5 = 0{,}243\%`$; $`0{,}3^8 = 0{,}0066\%`$. Fica abaixo de 0,1% com 6 tentativas ($`0{,}3^6 = 0{,}0729\%`$).

**Desafio.** Registro:

```python
import datetime

def registrar(numero, erro):
    with open("erros.log", "a", encoding="utf-8") as arquivo:
        agora = datetime.datetime.now().isoformat(timespec="seconds")
        arquivo.write(f"{agora} tentativa={numero} {type(erro).__name__} id={getattr(erro, 'request_id', None)}\n")
```

Chame `registrar(numero, erro)` dentro de cada `except` (o `"a"` abre para acrescentar). Para o fallback na recusa: ao ver `stop_reason == "refusal"`, refaça a chamada com `model="claude-sonnet-5-5"` uma única vez. Custa mais (Sonnet é 20 vezes mais caro que o Haiku por token) e, se a causa for o conteúdo, a recusa pode se repetir: limite a uma tentativa.

## 6.13 Outros provedores

**Básico.** Resultado pessoal. Confira especialmente números e termos técnicos (modelos pequenos erram mais).

**Intermediário.**

```python
import anthropic
from google import genai

claude = anthropic.Anthropic()
gemini = genai.Client()

def perguntar_claude(texto):
    r = claude.messages.create(model="claude-haiku-5-5", max_tokens=2048,
                               messages=[{"role": "user", "content": texto}])
    return "".join(b.text for b in r.content if b.type == "text")

def perguntar_gemini(texto):
    r = gemini.interactions.create(model="gemini-3.1-flash-lite", input=texto)
    return r.output_text

pergunta = "O que é o IPCA?"
print("CLAUDE:", perguntar_claude(pergunta))
print("GEMINI:", perguntar_gemini(pergunta))
```

**Desafio.** Modelo esperado de tabela: manchete, Haiku, Gemini, Ollama, concordância. O modelo de 1 bilhão de parâmetros tende a errar mais nas manchetes ambíguas (por exemplo "Dólar sobe 2% com tensão fiscal e Ibovespa fecha em queda"). Custo: Haiku, frações de centavo; Gemini grátis (com limites); Ollama zero em dinheiro.
