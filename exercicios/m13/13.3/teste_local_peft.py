"""13.3: testa a LOGICA de finetune_colab.py sem baixar pesos: cria um modelo Llama minusculo
com pesos aleatorios e um tokenizador treinado na hora. Nao aprende nada util; so prova que o
caminho PEFT + TRL roda sem erro e salva o adaptador. Rode: python teste_local_peft.py"""
import json
import os
import tempfile

from tokenizers import Tokenizer, models, pre_tokenizers, trainers
from transformers import LlamaConfig, LlamaForCausalLM, PreTrainedTokenizerFast

import finetune_colab as fc

corpus = []
for nome in ("copom_treino.jsonl", "copom_teste.jsonl"):
    with open(nome, encoding="utf-8") as f:
        for linha in f:
            ex = json.loads(linha)
            corpus += [m["content"] for m in ex["prompt"] + ex["completion"]]

tk = Tokenizer(models.BPE(unk_token="<unk>"))
tk.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
tk.train_from_iterator(corpus, trainers.BpeTrainer(
    vocab_size=400, special_tokens=["<unk>", "<pad>", "<eos>", "<|im_start|>", "<|im_end|>"],
    initial_alphabet=pre_tokenizers.ByteLevel.alphabet()))
tok = PreTrainedTokenizerFast(tokenizer_object=tk, unk_token="<unk>", pad_token="<pad>", eos_token="<eos>")
tok.chat_template = ("{% for m in messages %}<|im_start|>{{ m['role'] }}\n{{ m['content'] }}<|im_end|>\n{% endfor %}"
                     "{% if add_generation_prompt %}<|im_start|>assistant\n{% endif %}")

cfg = LlamaConfig(vocab_size=len(tok), hidden_size=64, intermediate_size=128, num_hidden_layers=2,
                  num_attention_heads=4, num_key_value_heads=4, max_position_embeddings=512,
                  pad_token_id=tok.pad_token_id, eos_token_id=tok.eos_token_id)
modelo = LlamaForCausalLM(cfg)

with tempfile.TemporaryDirectory() as d:
    saida = os.path.join(d, "adaptador")
    ajustado = fc.treinar(modelo, tok, saida=saida, epocas=1, usa_gpu=False)
    print("arquivos salvos:", sorted(os.listdir(saida)))
print(repr(fc.responde(ajustado, tok, "A inflação recua.")))

# recarregar o adaptador sobre um modelo-base novo e fundir (merge)
import torch
from peft import PeftModel
with tempfile.TemporaryDirectory() as d:
    saida = os.path.join(d, "adaptador")
    ajustado.save_pretrained(saida)
    base2 = LlamaForCausalLM(cfg)
    base2.load_state_dict({k: v for k, v in modelo.state_dict().items()}, strict=False)
    com_adaptador = PeftModel.from_pretrained(base2, saida)
    ids = tok("A Selic foi mantida.", return_tensors="pt")
    com_adaptador.eval()
    with torch.no_grad():
        antes = com_adaptador(**ids).logits
    fundido = com_adaptador.merge_and_unload()
    with torch.no_grad():
        depois = fundido(**ids).logits
    print("merge_and_unload preserva as saidas:", torch.allclose(antes, depois, atol=1e-4))
print("OK: o caminho PEFT + TRL roda")
