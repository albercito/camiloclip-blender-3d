"""Construye a Jose: humano en caricatura 3D toon con contorno negro,
parecido a Jose, gorra roja de béisbol con P blanca, reloj negro y
cadena de oro fina. Ajusta PIEL, PELO y rasgos faciales según la foto
de referencia que Jose adjunte la primera vez; luego guarda el
personaje como asset y reutilízalo consistente entre escenas y videos.
Babe queda solo como secundario opcional, no como protagonista.
Uso dentro de Blender o: blender --background --python scripts/personaje_jose.py
"""
import bpy, math
from blender_scene import material_toon, contorno

def esfera(nombre, loc, escala, color):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc)
    o = bpy.context.object; o.name = nombre; o.scale = escala
    bpy.ops.object.shade_smooth()
    o.data.materials.append(material_toon(nombre+'Mat', color)); contorno(o)
    return o

def caja(nombre, loc, escala, color, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = nombre; o.scale = escala
    bev = o.modifiers.new('Suave','BEVEL'); bev.width = 0.06; bev.segments = 3
    o.data.materials.append(material_toon(nombre+'Mat', color)); contorno(o)
    return o

def jose():
    piel=(0.72,0.5,0.36)  # ajustar según foto de Jose
    pelo=(0.08,0.06,0.05); rojo=(0.85,0.08,0.1); negro=(0.05,0.05,0.06)
    dorado=(0.95,0.75,0.2); blanco=(1,1,1)
    raiz = bpy.data.objects.new('Jose', None); bpy.context.collection.objects.link(raiz)
    partes=[]
    partes.append(esfera('Cabeza',(0,0,1.55),(0.42,0.4,0.42),piel))
    partes.append(caja('Cuerpo',(0,0,0.85),(0.34,0.24,0.42),rojo))
    # Gorra roja: media esfera + visera + P blanca (texto)
    gorra=esfera('Gorra',(0,0.02,1.78),(0.45,0.43,0.3),rojo); partes.append(gorra)
    partes.append(caja('Visera',(0,-0.48,1.72),(0.3,0.22,0.03),rojo))
    bpy.ops.object.text_add(location=(0,-0.43,1.82), rotation=(math.radians(90),0,0))
    p=bpy.context.object; p.name='LetraP'; p.data.body='P'; p.data.size=0.28
    p.data.align_x='CENTER'; p.data.materials.append(material_toon('Blanco',blanco))
    partes.append(p)
    # Ojos y boca (piezas intercambiables para expresiones)
    for x in (-0.15,0.15):
        partes.append(esfera('Ojo',(x,-0.38,1.58),(0.05,0.03,0.07),negro))
    partes.append(esfera('Boca',(0,-0.4,1.38),(0.09,0.03,0.045),(0.45,0.15,0.15)))
    # Rasgos humanos: pelo bajo la gorra, cejas, nariz y orejas
    partes.append(esfera('Pelo',(0,0.06,1.72),(0.44,0.42,0.34),pelo))
    for x in (-0.15,0.15):
        partes.append(caja('Ceja',(x,-0.4,1.68),(0.09,0.02,0.025),pelo))
        partes.append(esfera('Oreja',(x*2.8,0,1.55),(0.06,0.08,0.1),piel))
    partes.append(esfera('Nariz',(0,-0.43,1.5),(0.055,0.06,0.08),piel))
    # Brazos gruesos con manos; reloj negro en muñeca izquierda
    for lado,x in (('Izq',-0.45),('Der',0.45)):
        partes.append(caja('Brazo'+lado,(x,0,0.95),(0.09,0.09,0.32),piel))
        partes.append(esfera('Mano'+lado,(x,0,0.58),(0.1,0.1,0.1),piel))
    partes.append(caja('RelojNegro',(-0.45,0,0.72),(0.115,0.115,0.05),negro))
    # Cadena de oro cubana fina: toro aplastado al cuello
    bpy.ops.mesh.primitive_torus_add(location=(0,-0.08,1.22),
        rotation=(math.radians(75),0,0), major_radius=0.2, minor_radius=0.025)
    cadena=bpy.context.object; cadena.name='CadenaOro'
    cadena.data.materials.append(material_toon('Oro',dorado)); partes.append(cadena)
    # Piernas y zapatos
    for x in (-0.16,0.16):
        partes.append(caja('Pierna',(x,0,0.28),(0.11,0.11,0.26),(0.15,0.2,0.45)))
        partes.append(caja('Zapato',(x,-0.06,0.05),(0.13,0.2,0.06),blanco))
    for o in partes: o.parent = raiz
    return raiz

if __name__ == '__main__':
    jose(); print('Jose construido. Guárdalo como asset reutilizable.')
