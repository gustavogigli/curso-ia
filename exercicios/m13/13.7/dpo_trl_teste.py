"""13.7: roda o DPOTrainer do TRL num modelo MINUSCULO com pesos aleatorios, so para ver o formato dos
dados e o fluxo (nao aprende nada util). Em modelo de verdade, troque o modelo e o conjunto de dados.
Rode: pip install trl peft datasets tokenizers transformers torch ; python dpo_trl_teste.py"""
import copy
import os
import tempfile

from datasets import Dataset
from tokenizers import Tokenizer, models, pre_tokenizers, trainers
from transformers import LlamaConfig, LlamaForCausalLM, PreTrainedTokenizerFast
from trl import DPOConfig, DPOTrainer

# Formato de preferencia: o mesmo prompt, uma resposta escolhida (chosen) e uma rejeitada (rejected)
pares = [
    {"prompt": "O que e a Selic?",
     "chosen": "A Selic e a taxa basica de juros da economia brasileira, definida pelo Copom.",
     "rejected": "Nao sei, procure no Google."},
    {"prompt": "O que e o IPCA?",
     "chosen": "O IPCA e o indice oficial de inflacao, calculado pelo IBGE.",
     "rejected": "E um tipo de imposto."},
] * 8
dados = Dataset.from_list(pares)

textos = [p["prompt"] + " " + p["chosen"] + " " + p["rejected"] for p in pares]
tk = Tokenizer(models.BPE(unk_token="<unk>"))
tk.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
tk.train_from_iterator(textos, trainers.BpeTrainer(vocab_size=300, special_tokens=["<unk>", "<pad>", "<eos>"],
                       initial_alphabet=pre_tokenizers.ByteLevel.alphabet()))
tok = PreTrainedTokenizerFast(tokenizer_object=tk, unk_token="<unk>", pad_token="<pad>", eos_token="<eos>")

cfg = LlamaConfig(vocab_size=len(tok), hidden_size=32, intermediate_size=64, num_hidden_layers=2,
                  num_attention_heads=4, num_key_value_heads=4, max_position_embeddings=256,
                  pad_token_id=tok.pad_token_id, eos_token_id=tok.eos_token_id)
modelo = LlamaForCausalLM(cfg)

with tempfile.TemporaryDirectory() as d:
    config = DPOConfig(output_dir=os.path.join(d, "dpo"), beta=0.1, per_device_train_batch_size=4,
                       num_train_epochs=1, learning_rate=1e-3, logging_steps=1, save_strategy="no",
                       report_to="none", use_cpu=True, bf16=False, max_length=64)
    # modelo de referencia: uma COPIA congelada do modelo inicial (com PEFT/LoRA o TRL dispensa a copia)
    referencia = copy.deepcopy(modelo)
    treinador = DPOTrainer(model=modelo, ref_model=referencia, args=config, train_dataset=dados, processing_class=tok)
    treinador.train()
print("OK: DPOTrainer rodou")
