"""Contas de escala: FLOPs, tempo de GPU, memoria e leis de escala."""
import math

# ---- 1) FLOPs de treino: C = 6 * N * D (Kaplan et al., 2020; Hoffmann et al., 2022) ----
modelos = {                      # nome: (parametros N, tokens de treino D)
    "GPT-3 175B": (175e9, 300e9),
    "Gopher 280B": (280e9, 300e9),
    "Chinchilla 70B": (70e9, 1.4e12),
    "Llama 3 405B": (405e9, 15.6e12),
}
print(f"{'modelo':16s} {'N':>9s} {'D':>9s} {'tokens/param':>13s} {'C = 6ND (FLOPs)':>16s}")
for nome, (N, D) in modelos.items():
    print(f"{nome:16s} {N:9.2e} {D:9.2e} {D/N:13.1f} {6*N*D:16.2e}")

# ---- 2) Quanto tempo de GPU isso representa? ----
pico = 989e12            # FLOP/s, BF16 denso de uma H100 SXM (1.979 TFLOPS e o valor com esparsidade)
for mfu in (0.40,):
    C = 6 * 405e9 * 15.6e12
    gpu_s = C / (pico * mfu)
    print(f"\nLlama 3 405B com MFU {mfu:.0%}: {gpu_s/3600:,.0f} horas-GPU de H100")
    print(f"  com 16.000 GPUs: {gpu_s/16000/86400:.0f} dias")
    print(f"  a US$ 2 por hora-GPU (hipotese): US$ {gpu_s/3600*2/1e6:.0f} milhoes")

# ---- 3) Memoria ----
print()
for nome, N in (("mini-GPT (0,83 M)", 0.83e6), ("GPT-2 small", 124e6), ("Llama 3 8B", 8e9), ("Llama 3 405B", 405e9)):
    gb = lambda bytes_por_param: N * bytes_por_param / 1e9
    print(f"{nome:18s} pesos: fp32 {gb(4):9.3f} GB | bf16 {gb(2):9.3f} GB | int4 {gb(0.5):9.3f} GB "
          f"| treino com Adam (~16 B/param) {gb(16):10.2f} GB")

# ---- 4) Leis de escala de Hoffmann et al. (2022), ajuste parametrico ----
E_, A, B, alfa, beta = 1.69, 406.4, 410.7, 0.34, 0.28


def perda(N, D):
    return E_ + A / N**alfa + B / D**beta


print(f"\nL(N, D) = {E_} + {A}/N^{alfa} + {B}/D^{beta}")
for nome, (N, D) in modelos.items():
    print(f"  {nome:16s} perda prevista = {perda(N, D):.3f}")
print(f"  piso (N, D -> infinito) = {E_}")

# mesma conta de computacao (C = 6ND): quem ganha, 280B com 300B tokens ou 70B com 1,2T?
C = 5.76e23
N_opt = math.sqrt(C / 120)          # com D = 20 N, C = 6 N (20 N) = 120 N^2
print(f"\nBudget C = {C:.2e} FLOPs -> N otimo = {N_opt:.2e}, D = {20*N_opt:.2e}")
print(f"  perda com N otimo: {perda(N_opt, 20*N_opt):.3f} | com 280B e D = C/(6N): {perda(280e9, C/(6*280e9)):.3f}")

# ---- 5) Lei de potencia de Kaplan: dobrar N reduz a perda em quanto? ----
alfa_N = 0.076
print(f"\nKaplan: dobrar N multiplica L por 2^(-{alfa_N}) = {2**-alfa_N:.4f} (queda de {(1-2**-alfa_N)*100:.1f}%)")
print(f"        multiplicar N por 10 multiplica L por {10**-alfa_N:.4f} (queda de {(1-10**-alfa_N)*100:.1f}%)")
