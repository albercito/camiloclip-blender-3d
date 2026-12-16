"""Genera la voz de Jose con ElevenLabs desde el guion, automáticamente.

Lee la API key SOLO de la variable de entorno ELEVENLABS_API_KEY
(o de un archivo .env local, que nunca se sube a GitHub). La voz sale
de ELEVENLABS_VOICE_ID o del argumento --voz. Modelo por defecto:
eleven_multilingual_v2 (español).

Además del audio guarda los tiempos por palabra en
<salida>.palabras.json con el formato que usa subtitulos.py:
[{"palabra": "Hola", "inicio": 0.0, "fin": 0.3}, ...]
para sincronizar subtítulos y el plan segundo a segundo.

Uso:
    python voz_elevenlabs.py guion.txt voz.mp3
    python voz_elevenlabs.py guion.txt voz.mp3 --voz <voice_id>
    python voz_elevenlabs.py --listar-voces

Configuración (una sola vez, en Windows):
    setx ELEVENLABS_API_KEY "tu-key-de-elevenlabs"
    setx ELEVENLABS_VOICE_ID "el-id-de-tu-voz"
(cierra y abre la terminal después del setx)
"""
import argparse
import base64
import io
import json
import os
import re
import sys
import urllib.error
import urllib.request
import wave

API = "https://api.elevenlabs.io/v1"
MODELO_DEFECTO = "eleven_multilingual_v2"


def cargar_env_local():
    """Lee un .env junto al script o en la carpeta actual, sin pisar
    variables que ya estén en el entorno. El .env nunca va a GitHub."""
    aqui = os.path.dirname(os.path.abspath(__file__))
    for ruta in (os.path.join(os.getcwd(), ".env"),
                 os.path.join(aqui, "..", ".env"),
                 os.path.join(aqui, ".env")):
        if os.path.isfile(ruta):
            for linea in open(ruta, encoding="utf-8"):
                linea = linea.strip()
                if not linea or linea.startswith("#") or "=" not in linea:
                    continue
                clave, valor = linea.split("=", 1)
                os.environ.setdefault(clave.strip(),
                                      valor.strip().strip('"').strip("'"))
            break


def api_key():
    cargar_env_local()
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not key:
        sys.exit(
            "Falta la API key de ElevenLabs.\n"
            "1. Entra a elevenlabs.io -> tu perfil -> API Keys y crea una.\n"
            "2. En Windows, en una terminal:  setx ELEVENLABS_API_KEY \"tu-key\"\n"
            "3. Cierra y abre la terminal y vuelve a intentarlo.\n"
            "Nunca pegues la key en el chat ni la subas a GitHub.")
    return key


def peticion(ruta, key, datos=None):
    req = urllib.request.Request(
        API + ruta,
        data=json.dumps(datos).encode("utf-8") if datos is not None else None,
        headers={"xi-api-key": key, "Content-Type": "application/json",
                 "Accept": "application/json"},
        method="POST" if datos is not None else "GET")
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            return resp.read()
    except urllib.error.HTTPError as e:
        cuerpo = e.read().decode("utf-8", "replace")
        detalle = cuerpo
        try:
            d = json.loads(cuerpo).get("detail", {})
            detalle = d.get("message") or d.get("status") or cuerpo
        except Exception:
            pass
        if e.code in (401, 403):
            sys.exit("ElevenLabs rechazó la API key (inválida o sin permiso). "
                     "Revisa ELEVENLABS_API_KEY en elevenlabs.io -> API Keys. "
                     f"Detalle: {detalle}")
        if e.code == 402 or "quota" in cuerpo.lower() or "credit" in cuerpo.lower():
            sys.exit("ElevenLabs dice que no quedan créditos/caracteres en tu "
                     "plan. Revisa tu saldo en elevenlabs.io o adjunta el "
                     f"audio de tu voz ya grabado. Detalle: {detalle}")
        if e.code == 404:
            sys.exit("ElevenLabs no encontró esa voz (voice_id). Lista tus "
                     "voces con:  python voz_elevenlabs.py --listar-voces  "
                     f"y guarda el id correcto. Detalle: {detalle}")
        if e.code == 429:
            sys.exit("ElevenLabs limitó las peticiones por ahora (demasiadas "
                     f"seguidas). Espera un minuto y reintenta. Detalle: {detalle}")
        sys.exit(f"ElevenLabs respondió error {e.code}: {detalle}")
    except urllib.error.URLError as e:
        sys.exit(f"No se pudo conectar con ElevenLabs (¿internet?): {e.reason}")


def listar_voces(key):
    datos = json.loads(peticion("/voices", key))
    for v in datos.get("voices", []):
        print(f"{v.get('voice_id')}  {v.get('name')}  ({v.get('category', '')})")
    print("\nGuarda la tuya con:  setx ELEVENLABS_VOICE_ID \"el-id\"")


def palabras_desde_alignment(alignment, offset=0.0):
    """Alignment por carácter de ElevenLabs -> palabras con inicio/fin."""
    chars = alignment.get("characters", [])
    inicios = alignment.get("character_start_times_seconds", [])
    fines = alignment.get("character_end_times_seconds", [])
    palabras, actual, ini, fin = [], "", None, None
    for ch, t0, t1 in zip(chars, inicios, fines):
        if ch.isspace():
            if actual:
                palabras.append({"palabra": actual,
                                 "inicio": round(offset + ini, 3),
                                 "fin": round(offset + fin, 3)})
                actual, ini = "", None
        else:
            if ini is None:
                ini = t0
            actual += ch
            fin = t1
    if actual:
        palabras.append({"palabra": actual,
                         "inicio": round(offset + ini, 3),
                         "fin": round(offset + fin, 3)})
    return palabras


def trozos(texto, maximo=2400):
    """Parte guiones largos por frases para no pasar el límite por llamada."""
    if len(texto) <= maximo:
        return [texto]
    frases = re.split(r"(?<=[.!?…])\s+", texto)
    partes, actual = [], ""
    for f in frases:
        if len(actual) + len(f) + 1 > maximo and actual:
            partes.append(actual.strip())
            actual = ""
        actual += f + " "
    if actual.strip():
        partes.append(actual.strip())
    return partes


def generar(texto, salida, voice_id, modelo, con_tiempos=True):
    key = api_key()
    es_wav = salida.lower().endswith(".wav")
    formato = "pcm_44100" if es_wav else "mp3_44100_128"
    audio_total = b""
    palabras, offset = [], 0.0
    for parte in trozos(texto):
        cuerpo = {
            "text": parte,
            "model_id": modelo,
            "output_format": formato,
            "voice_settings": {"stability": 0.45, "similarity_boost": 0.8,
                               "style": 0.25, "use_speaker_boost": True},
        }
        if con_tiempos:
            crudo = peticion(f"/text-to-speech/{voice_id}/with-timestamps",
                             key, cuerpo)
            datos = json.loads(crudo)
            audio_total += base64.b64decode(datos["audio_base64"])
            alignment = datos.get("alignment") or {}
            nuevas = palabras_desde_alignment(alignment, offset)
            palabras += nuevas
            if nuevas:
                offset = nuevas[-1]["fin"] + 0.15
        else:
            audio_total += peticion(f"/text-to-speech/{voice_id}", key, cuerpo)

    if es_wav:
        with wave.open(salida, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(44100)
            w.writeframes(audio_total)
    else:
        with open(salida, "wb") as f:
            f.write(audio_total)
    print(f"Voz generada: {salida} ({len(audio_total) // 1024} KB)")

    if palabras:
        ruta_json = os.path.splitext(salida)[0] + ".palabras.json"
        with open(ruta_json, "w", encoding="utf-8") as f:
            json.dump(palabras, f, ensure_ascii=False, indent=1)
        print(f"Tiempos por palabra: {ruta_json} "
              f"({len(palabras)} palabras, {palabras[-1]['fin']:.1f} s) "
              "-> úsalos en subtitulos.py y en el plan segundo a segundo.")
    return salida


def main():
    p = argparse.ArgumentParser(description="Voz ElevenLabs desde el guion")
    p.add_argument("guion", nargs="?", help="archivo .txt con el guion")
    p.add_argument("salida", nargs="?", help="audio de salida (.mp3 o .wav)")
    p.add_argument("--voz", default=os.environ.get("ELEVENLABS_VOICE_ID"),
                   help="voice_id (o variable ELEVENLABS_VOICE_ID)")
    p.add_argument("--modelo", default=MODELO_DEFECTO)
    p.add_argument("--sin-tiempos", action="store_true",
                   help="no pedir timestamps (sin JSON de palabras)")
    p.add_argument("--listar-voces", action="store_true",
                   help="lista las voces de tu cuenta con su voice_id")
    args = p.parse_args()

    if args.listar_voces:
        listar_voces(api_key())
        return
    if not args.guion or not args.salida:
        p.error("uso: python voz_elevenlabs.py guion.txt voz.mp3")
    api_key()  # falla temprano con instrucciones si falta la key
    if not args.voz:
        sys.exit("Falta el voice_id de tu voz. Lista tus voces con:\n"
                 "  python voz_elevenlabs.py --listar-voces\n"
                 "y guarda la tuya:  setx ELEVENLABS_VOICE_ID \"el-id\"")
    texto = open(args.guion, encoding="utf-8").read().strip()
    if not texto:
        sys.exit(f"El guion {args.guion} está vacío.")
    generar(texto, args.salida, args.voz.strip(), args.modelo,
            con_tiempos=not args.sin_tiempos)


if __name__ == "__main__":
    main()
