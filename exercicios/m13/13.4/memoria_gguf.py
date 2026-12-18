"""13.4: estima a memoria de um modelo quantizado (GGUF) + KV cache. Rode: python memoria_gguf.py"""

# bits efetivos por peso (aproximados, incluem as escalas dos blocos)
BITS = {"F16": 16.0, "Q8_0": 8.5, "Q5_K_M": 5.7, "Q4_K_M": 4.85, "Q3_K_M": 3.9}


def pesos_gb(params_bilhoes, quant):
    return params_bilhoes * 1e9 * BITS[quant] / 8 / 1e9


def kv_cache_gb(camadas, kv_heads, dim_head, contexto, bytes_por=2):
    """K e V, por camada, por token: 2 * kv_heads * dim_head * bytes."""
    return 2 * camadas * kv_heads * dim_head * contexto * bytes_por / 1e9


def main():
    print("Modelo 8B (exemplo)")
    for q in BITS:
        print(f"  {q:7s} pesos = {pesos_gb(8, q):5.1f} GB")
    print("\nModelo 4B")
    for q in ("Q8_0", "Q4_K_M"):
        print(f"  {q:7s} pesos = {pesos_gb(4, q):5.1f} GB")
    # Exemplo de arquitetura: 36 camadas, 8 grupos KV, cabeca de 128, contexto 8192
    kv = kv_cache_gb(36, 8, 128, 8192)
    print(f"\nKV cache (36 camadas, 8 KV heads, d=128, 8192 tokens, fp16): {kv:.2f} GB")
    kv32 = kv_cache_gb(36, 8, 128, 32768)
    print(f"Mesmo modelo com 32768 tokens: {kv32:.2f} GB")
    total = pesos_gb(8, "Q4_K_M") + kv
    print(f"\n8B em Q4_K_M com 8192 de contexto: ~{total:.1f} GB + ~1 GB de sobra do programa")
    for ram in (8, 16, 32):
        print(f"  cabe em {ram} GB de memoria? {'sim' if total + 1 < ram * 0.7 else 'nao (deixe 30% para o Windows)'}")


if __name__ == "__main__":
    main()
