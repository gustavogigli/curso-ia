"""13.6: calcula o custo de transcrever, sintetizar e conversar por voz.
Os precos abaixo foram lidos nas paginas oficiais em 18/12/2026. Eles mudam: confira antes de decidir.
Rode: python custo_voz.py"""

# Transcricao: US$ por minuto de audio
TRANSCRICAO = {
    "Whisper local (faster-whisper)": 0.0,
    "ElevenLabs Scribe v3 (US$ 0,20/hora)": 0.20 / 60,
    "OpenAI gpt-transcribe": 0.0045,
    "OpenAI whisper-1 (marcado como descontinuado)": 0.006,
    "OpenAI gpt-live-transcribe (tempo real)": 0.017,
}
# Sintese de voz: US$ por 1.000 caracteres (ElevenLabs)
TTS = {"ElevenLabs v4 Turbo / Flash": 0.04, "ElevenLabs v4": 0.08}


def main():
    # Copom: coletiva de imprensa de ~1 hora, 8 reunioes por ano
    minutos = 60 * 8
    print(f"Audio por ano: {minutos} minutos")
    for nome, por_min in TRANSCRICAO.items():
        print(f"  {nome:48s} US$ {minutos * por_min:6.2f} por ano")

    # Um relatorio falado: 1.500 palavras ~ 9.000 caracteres
    chars = 9000
    print(f"\nLer em voz alta um texto de {chars:,} caracteres:")
    for nome, por_mil in TTS.items():
        print(f"  {nome:30s} US$ {chars / 1000 * por_mil:5.2f}")

    # Agente de voz de ponta a ponta (fala-fala), preco por minuto da pagina de precos
    ativo = 0.05
    print(f"\nAgente de voz, modelo cobrado por minuto ativo (US$ {ativo}/min): "
          f"10 minutos = US$ {10 * ativo:.2f}; 1.000 conversas de 5 min = US$ {1000 * 5 * ativo:,.2f}")

    # Alternativa cobrada por token de audio (SUPOSICAO de 600 tokens de audio por minuto de fala)
    tokens_por_min = 600
    entrada_mtok, saida_mtok = 10.0, 20.0      # US$/MTok de audio de um modelo "mini" de voz em tempo real
    ent = 5 * tokens_por_min
    sai = 5 * tokens_por_min
    custo = (ent * entrada_mtok + sai * saida_mtok) / 1_000_000
    print(f"Mesma conversa de 10 min, por token (5 min de cada lado): US$ {custo:.3f} "
          f"(sem contar o historico reenviado a cada turno)")


if __name__ == "__main__":
    main()
