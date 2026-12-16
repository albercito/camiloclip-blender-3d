"""Subtítulos .ass en golpes de 1-4 palabras, mayúsculas, blancos con
contorno oscuro y la palabra clave en amarillo (cifras y palabras
marcadas con "clave": true en el JSON).
Entrada: [{"palabra":"Hola","inicio":0.0,"fin":0.3}, ...]
Uso: python subtitulos.py palabras.json salida.ass
"""
import json, re, sys

AMARILLO = r"{\c&H00FFFF&}"   # amarillo en formato ASS (BGR)
BLANCO = r"{\c&HFFFFFF&}"

def ts(s):
    h=int(s//3600); m=int(s%3600//60); seg=s%60
    return f"{h}:{m:02d}:{seg:05.2f}"

def es_clave(p):
    return p.get('clave') or bool(re.search(r'\d|%|\$', p['palabra']))

def main():
    palabras=json.load(open(sys.argv[1],encoding='utf-8'))
    lineas=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","",
      "[V4+ Styles]",
      "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, Bold, Outline, Alignment, MarginV",
      "Style: Camilo,Arial Black,68,&H00FFFFFF,&H00000000,-1,7,2,430","",
      "[Events]","Format: Layer, Start, End, Style, Text"]
    grupo=[]
    def volcar(g):
        if not g: return
        texto=" ".join((AMARILLO if es_clave(p) else BLANCO)
                       + p['palabra'].upper() for p in g)
        lineas.append(f"Dialogue: 0,{ts(g[0]['inicio'])},{ts(g[-1]['fin'])},Camilo,{texto}")
    for p in palabras:
        if grupo and (len(grupo)>=4 or p['inicio']-grupo[-1]['fin']>0.35):
            volcar(grupo); grupo=[]
        grupo.append(p)
    volcar(grupo)
    open(sys.argv[2],'w',encoding='utf-8').write("\n".join(lineas))
    print(f"Subtítulos: {len(palabras)} palabras -> {sys.argv[2]}")

if __name__=='__main__': main()
