"""13.2: a matematica do LoRA e da quantizacao em 4 bits, com numeros.
Rode: python lora_matematica.py   (precisa de numpy)"""
import numpy as np

# 1) Parametros treinaveis: W tem d_saida x d_entrada; LoRA treina B (d_saida x r) e A (r x d_entrada)
d, r = 4096, 16
cheio = d * d
lora = d * r + r * d
print(f"W {d}x{d}: {cheio:,} parametros")
print(f"LoRA r={r}: {lora:,} parametros ({lora / cheio:.2%} do original)")

# 2) Modelo inteiro (estilo 7B): 32 camadas, LoRA em 4 matrizes de atencao (q,k,v,o), todas d x d
camadas, matrizes = 32, 4
total = camadas * matrizes * lora
print(f"\n7B com LoRA r={r} em q,k,v,o: {total:,} treinaveis ({total / 7e9:.3%} de 7 bilhoes)")

# 2b) LoRA em todas as camadas lineares: q,k,v,o (d x d) e MLP com 3 matrizes d x 11008
ff = 11008
por_camada = 4 * r * (d + d) + 3 * r * (d + ff)
total_tudo = camadas * por_camada
print(f"LoRA r={r} em todas as lineares: {total_tudo:,} treinaveis ({total_tudo / 7e9:.3%} de 7 bilhoes)")

# 3) Memoria: pesos em bits
def gb(params, bits):
    return params * bits / 8 / 1e9

for bits, nome in [(32, "fp32"), (16, "fp16/bf16"), (8, "int8"), (4, "4 bits")]:
    print(f"{nome:10s}: {gb(7e9, bits):5.1f} GB")

# 4) Por que posto baixo funciona: a atualizacao DeltaW = B @ A tem posto <= r
rng = np.random.default_rng(0)
B = rng.normal(size=(64, 4))
A = rng.normal(size=(4, 64))
delta = B @ A
print("\nposto de B@A (esperado 4):", np.linalg.matrix_rank(delta))

# 5) Melhor aproximacao de posto r de uma matriz qualquer (SVD, Eckart-Young)
M = rng.normal(size=(64, 4)) @ rng.normal(size=(4, 64)) + 0.05 * rng.normal(size=(64, 64))
U, S, Vt = np.linalg.svd(M)
for k in (1, 2, 4, 8):
    Mk = (U[:, :k] * S[:k]) @ Vt[:k]
    erro = np.linalg.norm(M - Mk) / np.linalg.norm(M)
    print(f"posto {k}: erro relativo {erro:.3f}")

# 6) Quantizacao absmax em 4 bits (16 niveis inteiros de -8 a 7), por blocos de 64 pesos
def quantiza_bloco(w, bits=4):
    qmax = 2 ** (bits - 1) - 1            # 7
    escala = np.abs(w).max() / qmax
    q = np.clip(np.round(w / escala), -qmax - 1, qmax)
    return q.astype(np.int8), escala

pesos = rng.normal(0, 0.02, size=4096)
blocos = pesos.reshape(-1, 64)
rec = np.concatenate([q * e for q, e in (quantiza_bloco(b) for b in blocos)])
print(f"\nerro medio absoluto 4 bits: {np.abs(pesos - rec).mean():.6f} (pesos tem desvio 0.02)")

# 7) Memoria do QLoRA para um modelo de 7B, valores aproximados (LoRA so em q,k,v,o, como acima)
base4 = gb(7e9, 4)
escalas_simples = 7e9 / 64 * 32 / 8 / 1e9          # uma escala fp32 (32 bits) por bloco de 64 pesos
escalas_dupla = 7e9 * 0.127 / 8 / 1e9              # com dupla quantizacao: ~0,127 bit por peso
adaptador = total * 2 / 1e9                        # pesos do LoRA em bf16
adam = total * 4 * 2 / 1e9                         # dois estados do Adam em fp32
grad = total * 2 / 1e9
soma = base4 + escalas_dupla + adaptador + grad + adam
print(f"\nQLoRA 7B: base {base4:.2f} + escalas {escalas_dupla:.2f} (sem dupla quantizacao: {escalas_simples:.2f})"
      f" + adaptador {adaptador:.2f} + gradientes {grad:.2f} + Adam {adam:.2f} = {soma:.2f} GB (sem ativacoes)")
completo = 7e9 * 16 / 1e9
print(f"Ajuste completo 7B (regra de ~16 bytes por parametro com Adam): {completo:.0f} GB")
