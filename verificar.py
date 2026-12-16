"""Verificación técnica del video final antes de entregar a Jose.

Con ffprobe/ffmpeg mide: duración, resolución, fps, códecs, volumen
integrado (LUFS) y pico, silencios/cortes de audio, y extrae
fotogramas (inicio, medio, final y cada N segundos) para revisarlos
visualmente: detalle, personaje, subtítulos, voto y tarjeta final.

Uso:
    python verificar.py camiloclip-tema.mp4
    python verificar.py camiloclip-tema.mp4 --cada 3 --carpeta revision

Requiere ffmpeg/ffprobe en el PATH. No modifica el video.
"""
import argparse
import json
import os
import re
import subprocess
import sys


def correr(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def sonda(video):
    codigo, salida = correr([
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", video])
    if codigo != 0:
        sys.exit(f"ffprobe no pudo leer {video}. ¿Está ffmpeg instalado?\n{salida}")
    return json.loads(salida)


def volumen(video):
    _, salida = correr([
        "ffmpeg", "-i", video, "-af", "loudnorm=print_format=json",
        "-f", "null", "-"])
    m = re.search(r"\{\s*\"input_i\".*?\}", salida, re.S)
    if not m:
        return None, None
    d = json.loads(m.group(0))
    return float(d["input_i"]), float(d["input_tp"])


def silencios(video):
    _, salida = correr([
        "ffmpeg", "-i", video, "-af", "silencedetect=noise=-45dB:d=0.8",
        "-f", "null", "-"])
    inicios = re.findall(r"silence_start: ([\d.]+)", salida)
    fines = re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)",
                        salida)
    return [(float(i), float(f), float(d))
            for i, (f, d) in zip(inicios, fines)]


def fotogramas(video, duracion, carpeta, cada):
    os.makedirs(carpeta, exist_ok=True)
    tiempos = {0.5, duracion / 2, max(0.0, duracion - 1.0)}
    t = 0.0
    while t < duracion:
        tiempos.add(round(t, 1))
        t += cada
    rutas = []
    for t in sorted(tiempos):
        ruta = os.path.join(carpeta, f"frame_{t:06.1f}s.jpg")
        codigo, _ = correr([
            "ffmpeg", "-y", "-ss", str(t), "-i", video,
            "-frames:v", "1", "-q:v", "3", ruta])
        if codigo == 0 and os.path.isfile(ruta):
            rutas.append((t, ruta))
    return rutas


def main():
    p = argparse.ArgumentParser(description="Verifica el video final CamiloClip")
    p.add_argument("video")
    p.add_argument("--cada", type=float, default=3.0,
                   help="extraer un fotograma cada N segundos (defecto 3)")
    p.add_argument("--carpeta", default="revision",
                   help="carpeta para los fotogramas de revisión")
    args = p.parse_args()
    if not os.path.isfile(args.video):
        sys.exit(f"No existe el video: {args.video}")

    datos = sonda(args.video)
    fmt = datos.get("format", {})
    duracion = float(fmt.get("duration", 0))
    video_s = next((s for s in datos["streams"]
                    if s["codec_type"] == "video"), {})
    audio_s = next((s for s in datos["streams"]
                    if s["codec_type"] == "audio"), None)
    ancho, alto = video_s.get("width"), video_s.get("height")
    fps = video_s.get("r_frame_rate", "?")
    try:
        num, den = fps.split("/")
        fps = round(int(num) / int(den), 2)
    except Exception:
        pass

    problemas, avisos = [], []
    print(f"Video: {args.video}")
    print(f"  Duración: {duracion:.1f} s   Resolución: {ancho}x{alto}   "
          f"FPS: {fps}   Códec: {video_s.get('codec_name')}")
    if (ancho, alto) != (1080, 1920):
        problemas.append(f"resolución {ancho}x{alto}, debe ser 1080x1920")
    if duracion < 55:
        avisos.append(f"dura {duracion:.0f} s; el formato CamiloClip es "
                      "mínimo 1 minuto salvo prueba pedida")
    if not audio_s:
        problemas.append("el video no tiene pista de audio")

    if audio_s:
        lufs, pico = volumen(args.video)
        if lufs is not None:
            print(f"  Volumen: {lufs:.1f} LUFS integrados, pico {pico:.1f} dBTP")
            if not (-16 <= lufs <= -12):
                problemas.append(f"volumen {lufs:.1f} LUFS, debe rondar -14")
            if pico > -0.5:
                problemas.append(f"pico {pico:.1f} dBTP, puede saturar (≤ -1)")
        for ini, fin, d in silencios(args.video):
            if ini > 1.0 and fin < duracion - 1.0:
                avisos.append(f"silencio de {d:.1f} s en {ini:.1f}-{fin:.1f} s "
                              "(¿corte de audio o pausa muerta?)")

    rutas = fotogramas(args.video, duracion, args.carpeta, args.cada)
    print(f"  Fotogramas de revisión: {len(rutas)} en {args.carpeta}/ "
          f"(cada {args.cada:.0f} s + inicio/medio/final)")

    print("\nRevisa a ojo cada fotograma y el video completo:")
    for punto in ("detalle en todo, nada low-poly pelado ni huecos vacíos",
                  "Jose consistente (gorra roja P, reloj, cadena) en cada escena",
                  "subtítulos palabra por palabra, sin errores, clave amarilla",
                  "lo que dice la voz pasa en pantalla ese mismo segundo",
                  "voto A/B dicho en voz alta y visible",
                  "tarjeta final «CamiloClip» con la o, completa 1,5-2 s"):
        print(f"  [ ] {punto}")

    if avisos:
        print("\nAvisos:")
        for a in avisos:
            print(f"  - {a}")
    if problemas:
        print("\nPROBLEMAS (corregir y volver a renderizar esa parte):")
        for pr in problemas:
            print(f"  - {pr}")
        sys.exit(1)
    print("\nParte técnica OK. Entrega solo cuando la revisión visual "
          "también pase completa.")


if __name__ == "__main__":
    main()
