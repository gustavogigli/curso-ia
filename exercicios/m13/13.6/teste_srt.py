from transcrever_local import tempo_srt, montar_srt
assert tempo_srt(12.5) == "00:00:12,500"
assert tempo_srt(3661.007) == "01:01:01,007"
print(montar_srt([(0, 2.5, " A Selic foi mantida."), (2.5, 5, "O IPCA recuou.")]))
print("OK")
