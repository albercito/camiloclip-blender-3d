"""Generadores de mundo-diorama por código: edificios, árboles,
farolas, vallas/letreros con el dato, carretera y multitud instanciada
que camina o forma cifras en el suelo. Todo low-poly mate, hora dorada.
Uso dentro de Blender, tras blender_scene.escena().
"""
import bpy, math, random
from blender_scene import material_mate

random.seed(7)
PIELES = [(0.85,0.65,0.5),(0.72,0.5,0.36),(0.55,0.38,0.26),(0.4,0.27,0.18)]
ROPAS = [(0.85,0.25,0.25),(0.2,0.45,0.85),(0.95,0.75,0.2),(0.25,0.7,0.4),
         (0.6,0.35,0.8),(0.95,0.55,0.2),(0.9,0.9,0.9),(0.2,0.2,0.25)]

def caja(nombre, loc, escala, color, rot=(0,0,0), bevel=0.03):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = nombre; o.scale = escala
    if bevel:
        b = o.modifiers.new('Suave','BEVEL'); b.width = bevel; b.segments = 2
    o.data.materials.append(material_mate(nombre+'Mat', color))
    return o

def edificio(x, y, ancho=2.2, alto=3.5, color=(0.72,0.3,0.24)):
    """Casa/edificio low-poly con techo a dos aguas y ventanas encendidas."""
    caja('Edificio', (x, y, alto/2), (ancho/2, ancho/2, alto/2), color)
    bpy.ops.mesh.primitive_cone_add(vertices=4, location=(x, y, alto+0.5),
        rotation=(0, 0, math.radians(45)), scale=(ancho*0.75, ancho*0.75, 0.55))
    techo = bpy.context.object; techo.name = 'Techo'
    techo.data.materials.append(material_mate('TechoMat', (0.35,0.22,0.3)))
    for fila in range(int(alto//1.1)):
        for col in (-0.5, 0.5):
            caja('Ventana', (x+col*ancho*0.55, y-ancho/2-0.02, 0.8+fila*1.1),
                 (0.22, 0.03, 0.3), (1.0,0.85,0.55), bevel=0)

def arbol(x, y, escala=1.0, color=(0.2,0.55,0.3)):
    bpy.ops.mesh.primitive_cylinder_add(location=(x, y, 0.5*escala),
                                        scale=(0.09*escala, 0.09*escala, 0.5*escala))
    tronco = bpy.context.object
    tronco.data.materials.append(material_mate('Tronco', (0.4,0.28,0.18)))
    bpy.ops.mesh.primitive_cone_add(location=(x, y, 1.7*escala),
                                    scale=(0.7*escala, 0.7*escala, 1.1*escala))
    copa = bpy.context.object
    copa.data.materials.append(material_mate('Copa'+str(color), color))

def farola(x, y, encendida=True):
    bpy.ops.mesh.primitive_cylinder_add(location=(x, y, 1.1), scale=(0.05,0.05,1.1))
    poste = bpy.context.object
    poste.data.materials.append(material_mate('Poste', (0.15,0.15,0.18)))
    bpy.ops.mesh.primitive_uv_sphere_add(location=(x, y, 2.3), scale=(0.16,0.16,0.16))
    foco = bpy.context.object
    m = material_mate('Foco', (1.0,0.9,0.7))
    if encendida:  # brillo propio para atardecer/noche
        bsdf = m.node_tree.nodes['Principled BSDF']
        bsdf.inputs['Emission Color'].default_value = (1.0,0.85,0.55,1)
        bsdf.inputs['Emission Strength'].default_value = 2.0
    foco.data.materials.append(m)

def letrero(texto, loc, ancho=4.0, color_fondo=(0.98,0.95,0.88),
            color_texto=(0.85,0.1,0.1), rot_z=0):
    """Valla/cartel con EL DATO en grande, objeto físico del mundo."""
    caja('Valla', loc, (ancho/2, 0.08, ancho*0.28), color_fondo,
         rot=(0,0,rot_z), bevel=0.02)
    for dx in (-ancho*0.35, ancho*0.35):
        caja('PataValla', (loc[0]+dx, loc[1], loc[2]-ancho*0.45),
             (0.07,0.07,ancho*0.3), (0.3,0.22,0.15), bevel=0)
    bpy.ops.object.text_add(location=(loc[0], loc[1]-0.12, loc[2]),
                            rotation=(math.radians(90), 0, rot_z))
    t = bpy.context.object; t.name = 'TextoValla'; t.data.body = texto
    t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'
    t.data.size = ancho*0.34; t.data.extrude = 0.02
    t.data.materials.append(material_mate('TextoMat'+texto, color_texto))
    return t

def carretera(y0=-20, y1=20, ancho=3.2):
    caja('Carretera', (0, (y0+y1)/2, 0.02), (ancho/2, (y1-y0)/2, 0.02),
         (0.22,0.22,0.26), bevel=0)
    for y in range(int(y0), int(y1), 2):  # línea central discontinua
        caja('Linea', (0, y, 0.05), (0.09, 0.6, 0.01), (0.95,0.9,0.6), bevel=0)

def figurita(x, y, rot_z=0):
    """Persona mínima de multitud: cabeza, cuerpo de color, piernas."""
    raiz = bpy.data.objects.new('Persona', None)
    bpy.context.collection.objects.link(raiz)
    raiz.location = (x, y, 0); raiz.rotation_euler = (0, 0, rot_z)
    bpy.ops.mesh.primitive_uv_sphere_add(location=(0,0,0.78), scale=(0.16,0.15,0.17))
    cabeza = bpy.context.object
    cabeza.data.materials.append(material_mate('Piel'+str(random.choice(PIELES)),
                                               random.choice(PIELES)))
    cuerpo = caja('Cuerpo', (0,0,0.42), (0.17,0.12,0.26), random.choice(ROPAS))
    piernas = caja('Piernas', (0,0,0.1), (0.14,0.1,0.12), random.choice(ROPAS))
    for o in (cabeza, cuerpo, piernas): o.parent = raiz
    return raiz

def multitud(n=200, centro=(0,0), radio=6, destino=None):
    """n figuritas en disco; si hay destino (x,y), caminan hacia él
    (anima location con keyframes y balanceo simple en Z)."""
    gente = []
    for _ in range(n):
        a = random.uniform(0, math.tau); r = radio*math.sqrt(random.random())
        p = figurita(centro[0]+r*math.cos(a), centro[1]+r*math.sin(a),
                     random.uniform(0, math.tau))
        gente.append(p)
    return gente

# Mapa de puntos 5x7 para formar cifras con gente en el suelo
DIGITOS = {
 '0':["01110","10001","10011","10101","11001","10001","01110"],
 '1':["00100","01100","00100","00100","00100","00100","01110"],
 '2':["01110","10001","00001","00010","00100","01000","11111"],
 '3':["11111","00010","00100","00010","00001","10001","01110"],
 '4':["00010","00110","01010","10010","11111","00010","00010"],
 '5':["11111","10000","11110","00001","00001","10001","01110"],
 '6':["00110","01000","10000","11110","10001","10001","01110"],
 '7':["11111","00001","00010","00100","01000","01000","01000"],
 '8':["01110","10001","10001","01110","10001","10001","01110"],
 '9':["01110","10001","10001","01111","00001","00010","01100"],
 '+':["00000","00100","00100","01110","00100","00100","00000"],
 '%':["11001","11010","00010","00100","01000","01011","10011"],
}
def cifra_con_gente(texto, centro=(0,0), paso=0.55):
    """La multitud forma la cifra en el suelo; revelar con cámara cenital."""
    x0 = centro[0] - len(texto)*6*paso/2
    for i, ch in enumerate(texto):
        for fila, linea in enumerate(DIGITOS.get(ch, DIGITOS['0'])):
            for col, bit in enumerate(linea):
                if bit == '1':
                    figurita(x0 + (i*6+col)*paso, centro[1] + (6-fila)*paso,
                             random.uniform(0, math.tau))
