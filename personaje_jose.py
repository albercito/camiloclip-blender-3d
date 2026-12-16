"""Construye a Jose: humano parecido a Jose, estilizado para el
mundo-diorama low-poly (materiales mate, sin contorno), gorra roja de
béisbol con P blanca, reloj negro y cadena de oro fina.
Dos tamaños del mismo asset: Jose en el mundo (pequeño, dentro del
escenario) y Jose héroe (grande, gancho/cierre con voto A/B).
Ajusta PIEL, PELO y rasgos según la foto que Jose adjunte la primera
vez; luego guarda el personaje como asset y reutilízalo consistente
entre escenas y videos.
Uso dentro de Blender o: blender --background --python scripts/personaje_jose.py
"""
import bpy, math
from blender_scene import material_mate

PIEL = (0.72, 0.5, 0.36)   # ajustar según foto de Jose
PELO = (0.08, 0.06, 0.05)
ROJO = (0.85, 0.08, 0.1); NEGRO = (0.05, 0.05, 0.06)
ORO = (0.95, 0.75, 0.2); BLANCO = (1, 1, 1)

def esfera(nombre, loc, escala, color):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc)
    o = bpy.context.object; o.name = nombre; o.scale = escala
    bpy.ops.object.shade_smooth()
    o.data.materials.append(material_mate(nombre+'Mat', color))
    return o

def caja(nombre, loc, escala, color, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = nombre; o.scale = escala
    bev = o.modifiers.new('Suave','BEVEL'); bev.width = 0.05; bev.segments = 3
    o.data.materials.append(material_mate(nombre+'Mat', color))
    return o

def jose(escala=1.0, nombre='Jose'):
    """escala 1 = héroe (~1.9 m); ~0.55 = Jose dentro del diorama."""
    raiz = bpy.data.objects.new(nombre, None)
    bpy.context.collection.objects.link(raiz)
    partes = []
    partes.append(esfera('Cabeza',(0,0,1.55),(0.4,0.38,0.4),PIEL))
    partes.append(caja('Cuerpo',(0,0,0.85),(0.32,0.22,0.4),ROJO))
    # Pelo bajo la gorra + rasgos humanos
    partes.append(esfera('Pelo',(0,0.07,1.7),(0.42,0.4,0.32),PELO))
    for x in (-0.14,0.14):
        partes.append(esfera('Ojo',(x,-0.36,1.58),(0.045,0.03,0.065),NEGRO))
        partes.append(caja('Ceja',(x,-0.38,1.68),(0.085,0.02,0.022),PELO))
        partes.append(esfera('Oreja',(x*2.7,0,1.55),(0.055,0.075,0.095),PIEL))
    partes.append(esfera('Nariz',(0,-0.41,1.5),(0.05,0.055,0.075),PIEL))
    partes.append(esfera('Boca',(0,-0.38,1.37),(0.085,0.03,0.04),(0.45,0.15,0.15)))
    # Gorra roja: media esfera + visera + P blanca
    partes.append(esfera('Gorra',(0,0.02,1.76),(0.43,0.41,0.28),ROJO))
    partes.append(caja('Visera',(0,-0.46,1.7),(0.28,0.2,0.03),ROJO))
    bpy.ops.object.text_add(location=(0,-0.41,1.8), rotation=(math.radians(90),0,0))
    p = bpy.context.object; p.name = 'LetraP'; p.data.body = 'P'
    p.data.size = 0.26; p.data.align_x = 'CENTER'
    p.data.materials.append(material_mate('Blanco', BLANCO)); partes.append(p)
    # Brazos con manos; reloj negro en muñeca izquierda
    for lado, x in (('Izq',-0.43),('Der',0.43)):
        partes.append(caja('Brazo'+lado,(x,0,0.95),(0.085,0.085,0.3),PIEL))
        partes.append(esfera('Mano'+lado,(x,0,0.58),(0.095,0.095,0.095),PIEL))
    partes.append(caja('RelojNegro',(-0.43,0,0.72),(0.11,0.11,0.05),NEGRO))
    # Cadena de oro cubana fina
    bpy.ops.mesh.primitive_torus_add(location=(0,-0.08,1.2),
        rotation=(math.radians(75),0,0), major_radius=0.19, minor_radius=0.024)
    cadena = bpy.context.object; cadena.name = 'CadenaOro'
    cadena.data.materials.append(material_mate('Oro', ORO, rugosidad=0.35))
    partes.append(cadena)
    # Piernas y zapatos
    for x in (-0.15,0.15):
        partes.append(caja('Pierna',(x,0,0.28),(0.105,0.105,0.25),(0.15,0.2,0.45)))
        partes.append(caja('Zapato',(x,-0.06,0.05),(0.125,0.19,0.055),BLANCO))
    for o in partes: o.parent = raiz
    raiz.scale = (escala, escala, escala)
    return raiz

if __name__ == '__main__':
    jose(1.0, 'JoseHeroe')
    jose(0.55, 'JoseMundo')
    print('Jose construido (héroe y mundo). Guárdalo como asset reutilizable.')
