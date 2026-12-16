"""Mezcla voz + música con ducking + normaliza a -14 LUFS (ffmpeg).
Uso: python mezcla_audio.py voz.mp3 musica.mp3 salida.m4a [efectos.wav]
La música baja sola cuando Jose habla y sube en los silencios/escena fuerte.
"""
import subprocess, sys

def main():
    voz, musica, salida = sys.argv[1], sys.argv[2], sys.argv[3]
    filtro = ("[1:a]volume=0.35[mus];"
              "[mus][0:a]sidechaincompress=threshold=0.03:ratio=8:attack=80:release=600[duck];"
              "[0:a][duck]amix=inputs=2:normalize=0,"
              "loudnorm=I=-14:TP=-1:LRA=11[out]")
    cmd=["ffmpeg","-y","-i",voz,"-stream_loop","-1","-i",musica,
         "-filter_complex",filtro,"-map","[out]","-shortest",salida]
    subprocess.run(cmd,check=True)
    print("Mezcla lista:",salida)

if __name__=='__main__': main()
