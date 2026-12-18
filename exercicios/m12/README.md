# Exercícios do módulo 12: Deep learning e transformers

Tudo roda na CPU do seu notebook, sem chave de API e sem custo. Trabalhe na pasta `~\cursos\deep-learning`, com o ambiente virtual ativado (criado no capítulo 12.1) e o PyTorch instalado (capítulo 12.5). Os programas de cada capítulo estão em `exercicios\m12\12.X\`; os capítulos 12.7, 12.8, 12.11 e 12.12 usam `machado_dados.py`, que baixa e prepara os romances de Machado de Assis na pasta `dados\`. Soluções comentadas, com o código testado, em [`solucoes.md`](solucoes.md).

| Cap. | Seção | Exercícios | O que entregar | Arquivos |
| --- | --- | --- | --- | --- |
| 12.1 | [Exercícios do 12.1](../../APOSTILA.md) | Neurônio de crédito; duas camadas lineares; gradiente que desaparece | Código e saídas | `12.1/neuronio.py`, `ativacoes.py` |
| 12.2 | [Exercícios do 12.2](../../APOSTILA.md) | Parâmetros de uma 5-8-4-1; rede 3-4-2-1; softmax estável | Código e saídas | `12.2/forward.py` |
| 12.3 | [Exercícios do 12.3](../../APOSTILA.md) | Um passo à mão; MSE e entropia cruzada; lote, mini-batch e SGD | Contas e tabela de passadas | `12.3/gradiente.py` |
| 12.4 | [Exercícios do 12.4](../../APOSTILA.md) | Backward à mão com y = 8; sigmoid no `Valor`; checagem numérica de gradiente | Código do `Valor` ampliado | `12.4/autograd.py`, `grafo_a_mao.py`, `treino_xor.py` |
| 12.5 | [Exercícios do 12.5](../../APOSTILA.md) | Operações com tensores; gradiente do neurônio; gradiente descendente manual | Código e saídas | `12.5/tensores.py` |
| 12.6 | [Exercícios do 12.6](../../APOSTILA.md) | Reta contra rede; early stopping; rede contra regressão logística | Curvas ou tabela | `12.6/treino_mlp.py` |
| 12.7 | [Exercícios do 12.7](../../APOSTILA.md) | Bigramas à mão; trigramas; o gradiente converge para a contagem | Perdas medidas | `12.7/machado_dados.py`, `bigramas.py` |
| 12.8 | [Exercícios do 12.8](../../APOSTILA.md) | Tamanho de uma tabela; variar a dimensão; variar o contexto | Tabela de perdas | `12.8/embeddings_char.py` |
| 12.9 | [Exercícios do 12.9](../../APOSTILA.md) | Linha da atenção à mão; efeito do raiz de d; atenção própria igual à do PyTorch | Função `atencao` | `12.9/self_attention.py` |
| 12.10 | [Exercícios do 12.10](../../APOSTILA.md) | Parâmetros de um bloco; tempo contra comprimento; GPT completo com contagem exata | Classe e contagem | `12.10/bloco_transformer.py` |
| 12.11 | [Exercícios do 12.11](../../APOSTILA.md) | Fusões à mão; bytes por token contra vocabulário; mini-GPT com tokens | Tabela ou gráfico | `12.11/bpe.py` |
| 12.12 | [Exercícios do 12.12](../../APOSTILA.md) | Temperaturas; retirar a máscara causal; uma variação à escolha | Amostras e perdas (vira o projeto 9) | `12.12/mini_gpt.py` |
| 12.13 | [Exercícios do 12.13](../../APOSTILA.md) | FLOPs e horas-GPU de um modelo de 7 bi; lei de Kaplan; otimizar L(N, D) | Código e respostas | `12.13/calculo_escala.py` |

Antes de entregar, apague os arquivos grandes que os programas criam (`dados\`, `mlp.pt`, `gpt.pt`): eles não devem ir para o Git.
