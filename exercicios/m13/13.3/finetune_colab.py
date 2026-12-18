"""13.3: ajuste fino com LoRA (PEFT + TRL) de um modelo aberto pequeno, no Colab gratis (GPU T4).
Cole cada bloco "# %%" numa celula do notebook, ou rode o arquivo inteiro com: python finetune_colab.py
Antes: python dados_copom.py  (gera copom_treino.jsonl e copom_teste.jsonl)"""
import json
import sys

import torch
from datasets import load_dataset
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer
from trl import SFTConfig, SFTTrainer

MODELO = "Qwen/Qwen3-0.6B"      # ~0,6 bilhao de parametros; cabe folgado na T4 (15 GB)
SAIDA = "qwen3-0.6b-copom-lora"


def treinar(modelo, tokenizador, saida=SAIDA, epocas=3, usa_gpu=True):
    dados = load_dataset("json", data_files={"train": "copom_treino.jsonl"})["train"]

    lora = LoraConfig(
        r=16,                         # posto das matrizes A e B
        lora_alpha=32,                # escala = alpha / r = 2
        lora_dropout=0.05,
        target_modules="all-linear",  # aplica LoRA em todas as camadas lineares
        task_type="CAUSAL_LM",
    )
    config = SFTConfig(
        output_dir=saida,
        num_train_epochs=epocas,
        per_device_train_batch_size=4,
        gradient_accumulation_steps=2,   # lote efetivo = 4 x 2 = 8
        learning_rate=2e-4,              # LoRA aguenta taxa maior que o ajuste completo
        logging_steps=5,
        save_strategy="no",
        max_length=256,
        fp16=usa_gpu,                    # a T4 nao tem bf16; em CPU deixe False
        bf16=False,                      # o TRL liga bf16 sozinho se achar que da; aqui desligamos
        use_cpu=not usa_gpu,
        report_to="none",
    )
    treinador = SFTTrainer(model=modelo, args=config, train_dataset=dados,
                           processing_class=tokenizador, peft_config=lora)
    treinador.model.print_trainable_parameters()
    treinador.train()
    treinador.save_model(saida)          # salva so o adaptador (alguns MB)
    return treinador.model


def responde(modelo, tokenizador, trecho):
    msgs = [
        {"role": "system", "content": "Classifique o trecho de comunicado do Copom. Responda somente em JSON."},
        {"role": "user", "content": trecho},
    ]
    kwargs = {"enable_thinking": False}   # Qwen3: desliga o modo de raciocinio
    ids = tokenizador.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt",
                                          return_dict=True, **kwargs).to(modelo.device)
    with torch.no_grad():
        saida = modelo.generate(**ids, max_new_tokens=20, do_sample=False)
    return tokenizador.decode(saida[0, ids["input_ids"].shape[1]:], skip_special_tokens=True)


def avaliar(modelo, tokenizador):
    certos = total = 0
    with open("copom_teste.jsonl", encoding="utf-8") as f:
        for linha in f:
            ex = json.loads(linha)
            esperado = ex["completion"][0]["content"]
            obtido = responde(modelo, tokenizador, ex["prompt"][1]["content"]).strip()
            certos += obtido == esperado
            total += 1
    print(f"acerto exato no teste: {certos}/{total}")


if __name__ == "__main__":
    gpu = torch.cuda.is_available()
    if not gpu:
        print("Sem GPU: o script roda, mas devagar. No Colab: Ambiente de execucao > Alterar tipo > T4 GPU.")
    tok = AutoTokenizer.from_pretrained(MODELO)
    # float32 + fp16 misto e o caminho seguro na T4 (sem bf16)
    base = AutoModelForCausalLM.from_pretrained(MODELO, dtype=torch.float32)
    if len(sys.argv) > 1 and sys.argv[1] == "antes":
        avaliar(base.to("cuda" if gpu else "cpu"), tok)
        raise SystemExit
    ajustado = treinar(base, tok, usa_gpu=gpu)
    avaliar(ajustado, tok)
