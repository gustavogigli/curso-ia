"""13.6: transcreve um audio com Whisper aberto, na sua maquina (faster-whisper, sem API, sem custo).
Uso: python transcrever_local.py entrevista.mp3 [modelo]     (modelo: tiny, base, small, medium...)
Instalar: pip install faster-whisper     (baixa os pesos do Hugging Face na primeira vez)
Gera entrevista.txt e entrevista.srt ao lado do audio."""
import sys
from pathlib import Path


def tempo_srt(segundos: float) -> str:
    """12.5 -> 00:00:12,500"""
    ms = round(segundos * 1000)
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def montar_srt(segmentos) -> str:
    """segmentos: lista de (inicio, fim, texto)."""
    blocos = []
    for i, (ini, fim, texto) in enumerate(segmentos, start=1):
        blocos.append(f"{i}\n{tempo_srt(ini)} --> {tempo_srt(fim)}\n{texto.strip()}\n")
    return "\n".join(blocos)


def main():
    from faster_whisper import WhisperModel
    audio = Path(sys.argv[1])
    nome_modelo = sys.argv[2] if len(sys.argv) > 2 else "small"
    modelo = WhisperModel(nome_modelo, device="cpu", compute_type="int8")
    segmentos, info = modelo.transcribe(str(audio), language="pt", vad_filter=True)
    print(f"idioma: {info.language}, duração: {info.duration:.0f} s")
    lista = [(s.start, s.end, s.text) for s in segmentos]
    audio.with_suffix(".txt").write_text(" ".join(t.strip() for _, _, t in lista), encoding="utf-8")
    audio.with_suffix(".srt").write_text(montar_srt(lista), encoding="utf-8")
    print(f"{len(lista)} trechos salvos em {audio.with_suffix('.txt')} e {audio.with_suffix('.srt')}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Uso: python transcrever_local.py audio.mp3 [modelo]")
    main()
