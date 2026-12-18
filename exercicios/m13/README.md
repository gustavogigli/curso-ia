# Exercícios do módulo 13: Tópicos avançados

Todos os arquivos ficam nesta pasta, em subpastas por capítulo. Soluções comentadas em `solucoes.md`. Os scripts foram escritos para o PowerShell do Windows com Python 3.14 (`py -3.14 -m venv .venv`). Nenhum exercício precisa de chave de API, exceto onde está marcado com o custo.

| Capítulo | Exercícios | Arquivos | O que entregar | Custo |
| --- | --- | --- | --- | --- |
| 13.1 Prompt, RAG ou fine-tuning | 3 | `13.1/custos_prompt_rag_ft.py` | respostas dos exercícios e a função `escolher` | US$ 0 |
| 13.2 LoRA e QLoRA | 3 | `13.2/lora_matematica.py` | contas à mão e o código da SVD | US$ 0 |
| 13.3 Fine-tuning no Colab | 3 | `13.3/dados_copom.py`, `lora_na_mao.py`, `finetune_colab.py`, `teste_local_peft.py` | tabela de posto x perda; acerto antes e depois no Colab | US$ 0 (Colab grátis) |
| 13.4 Modelos locais | 3 | `13.4/memoria_gguf.py`, `chat_local.py`, `chat_compat_openai.py`, `servidor_falso.py` | tamanho de modelos, comparação de 2 modelos, `resumir_local.py` | US$ 0 |
| 13.5 Multimodal | 3 | `13.5/custo_imagem.py`, `triagem_pdf.py`, `ler_documento.py`, `teste_local.py` | tokens de imagem, extração de um release e a função `verifica` | cerca de US$ 0,001 a 0,01 (Haiku 5.5) |
| 13.6 Voz | 3 | `13.6/custo_voz.py`, `transcrever_local.py`, `teste_srt.py` | custos, transcrição local, script de resumo | US$ 0 (local); resumo no Haiku 5.5 cerca de US$ 0,002 por hora de áudio |
| 13.7 RLHF, DPO | 3 | `13.7/dpo_loss.py`, `dpo_trl_teste.py` | contas de perda e o desenho do conjunto de preferências | US$ 0 |
| 13.8 Raciocínio | 3 | `13.8/votacao.py`, `efeito_esforco.py` | experimento de votação e mini-benchmark de esforço | US$ 0 a cerca de US$ 0,02 (Haiku 5.5) |
| 13.9 Interpretabilidade | 3 | `13.9/autoencoder_esparso.py` | variações do SAE e contagem de unidades monossemânticas | US$ 0 |
| 13.10 Ler um paper | 3 | `13.10/contar_parametros.py` | diagrama, contas e a ficha de leitura do artigo do LoRA | US$ 0 a cerca de US$ 0,01 (opcional) |

Alternativas grátis às chamadas de API: modelos locais com Ollama ou LM Studio (13.4), camada grátis do Gemini (6.13) e o Colab grátis (13.3).

Para limpar antes de entregar: apague as pastas `__pycache__` e `.venv` de cada exercício.
