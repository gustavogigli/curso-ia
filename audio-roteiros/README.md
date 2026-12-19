# Aulas em áudio

Um roteiro por capítulo (`cap-X.Y.txt`), escrito para ser ouvido: aula falada de 7 a 9 minutos, não a leitura da apostila. As regras de escrita estão em `COMO-ESCREVER.md`.

Os MP3 ficam em `site/audio/cap-X-Y.mp3` (voz pt-BR-AntonioNeural, MP3 mono 32 kbps) e a lista com a duração em `site/audio/audios.json`. O `build.py` só mostra o player dos capítulos que têm MP3. O player aparece no app (GitHub Pages); no hub do Claude aparece um link para a mesma aula no app.

Para refazer um áudio depois de mudar o roteiro: apague o MP3, rode `gerar_audio.py` (precisa de `pip install edge-tts` e do ffmpeg; os caminhos no topo do script são da máquina onde ele foi gerado) e atualize o `audios.json`.
