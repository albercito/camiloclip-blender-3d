"""Generadores de mundo-diorama de ALTA DENSIDAD por código.

Lo que hace rico al reel de referencia NO es una caja bonita: es la
suma de textura en cada superficie + detalle secundario en cada asset
(marcos, cornisas, toldos, ruedas, lámparas) + cientos de instancias
(bosque, multitud, banderines) + props pequeños por todas partes.
Cada función de aquí construye el asset COMPLETO con ese detalle.
Prohibido: primitivas peladas de color plano llegando a cámara.
Uso dentro de Blender, tras blender_scene.escena().
"""
import bpy, math, random
from blender_scene import (material_pbr, material_ladrillo, material_suelo,
                           material_cristal, material_emisivo,
                           detalle_geometria, desplazar)

random.seed(7)
PIELES = [(0.85, 0.65, 0.5), (0.72, 0.5, 0.36), (0.55, 0.38, 0.26),
          (0.4, 0.27, 0.18), (0.92, 0.74, 0.6)]
ROPAS = [(0.85, 0.25, 0.25), (0.2, 0.45, 0.85), (0.95, 0.75, 0.2),
         (0.25, 0.7, 0.4), (0.6, 0.35, 0.8), (0.95, 0.55, 0.2),
         (0.9, 0.9, 0.9), (0.2, 0.2, 0.25), (0.1, 0.6, 0.6)]
VERDES = [(0.16, 0.45, 0.24), (0.22, 0.58, 0.28), (0.12, 0.38, 0.3),
          (0.35, 0.62, 0.25)]
OTONO = [(0.85, 0.3, 0.12), (0.92, 0.55, 0.1), (0.95, 0.75, 0.15),
         (0.75, 0.2, 0.2)]

# ---------------------------------------------------------------- primitivas ricas
def caja(nombre, loc, escala, color=None, material=None, rot=(0, 0, 0),
         bevel=0.025, subdiv=0):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = nombre; o.scale = escala
    detalle_geometria(o, bevel=min(bevel, min(escala) * 0.45) if bevel else 0,
                      segmentos=4, subdiv=subdiv)
    o.data.materials.append(material or material_pbr(
        nombre + 'Mat' + str(color), color, variacion=0.14))
    return o

def cilindro(nombre, loc, radio, alto, color=None, material=None,
             rot=(0, 0, 0), vertices=24):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radio,
                                        depth=alto, location=loc, rotation=rot)
    o = bpy.context.object; o.name = nombre
    detalle_geometria(o, bevel=0.012, segmentos=3)
    o.data.materials.append(material or material_pbr(
        nombre + 'Mat' + str(color), color, variacion=0.14))
    return o

def esfera(nombre, loc, escala, color=None, material=None, irregular=0.0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24,
                                         location=loc)
    o = bpy.context.object; o.name = nombre; o.scale = escala
    detalle_geometria(o, bevel=0, subdiv=1)
    if irregular:
        desplazar(o, fuerza=irregular, escala=0.55)
    o.data.materials.append(material or material_pbr(
        nombre + 'Mat' + str(color), color, variacion=0.2,
        escala_ruido=9.0, bump=0.4))
    return o

def cono(nombre, loc, radio, alto, color=None, material=None, vertices=24,
         irregular=0.0):
    bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=radio,
                                    radius2=0.0, depth=alto, location=loc)
    o = bpy.context.object; o.name = nombre
    detalle_geometria(o, bevel=0, subdiv=1)
    if irregular:
        desplazar(o, fuerza=irregular, escala=0.6)
    o.data.materials.append(material or material_pbr(
        nombre + 'Mat' + str(color), color, variacion=0.22,
        escala_ruido=10.0, bump=0.45))
    return o

def raiz_vacia(nombre, loc, rot_z=0):
    r = bpy.data.objects.new(nombre, None)
    bpy.context.collection.objects.link(r)
    r.location = loc; r.rotation_euler = (0, 0, rot_z)
    return r

def emparentar(partes, raiz):
    for o in partes:
        o.parent = raiz
    return raiz

# ---------------------------------------------------------------- arquitectura
def ventana(x, y, z, ancho=0.34, alto=0.52, encendida=False):
    """Marco blanco + cristal + travesaños: la ventana del reel tiene
    4 piezas, no un rectángulo pegado."""
    partes = [caja('MarcoVentana', (x, y, z), (ancho / 2 + 0.035, 0.035,
                   alto / 2 + 0.035), (0.96, 0.94, 0.9), bevel=0.012)]
    cristal = (material_emisivo('VentanaLuz', (1.0, 0.82, 0.5), 1.6)
               if encendida else material_cristal())
    partes.append(caja('Cristal', (x, y - 0.012, z),
                       (ancho / 2, 0.02, alto / 2), material=cristal,
                       bevel=0.006))
    partes.append(caja('TravesanoV', (x, y - 0.03, z), (0.018, 0.012, alto / 2),
                       (0.96, 0.94, 0.9), bevel=0.004))
    partes.append(caja('TravesanoH', (x, y - 0.03, z), (ancho / 2, 0.012, 0.018),
                       (0.96, 0.94, 0.9), bevel=0.004))
    partes.append(caja('Alfeizar', (x, y - 0.05, z - alto / 2 - 0.05),
                       (ancho / 2 + 0.06, 0.06, 0.03), (0.9, 0.87, 0.82),
                       bevel=0.01))
    return partes

def edificio(x, y, ancho=2.4, fondo=2.2, alto=3.6, color=(0.62, 0.24, 0.16),
             rot_z=0, tienda=False):
    """Edificio completo: fachada de ladrillo texturizada, cornisa,
    frontón escalonado, techo de tejas, chimenea, ventanas con marco,
    puerta y toldo a rayas si es tienda."""
    raiz = raiz_vacia('Edificio', (x, y, 0), rot_z)
    partes = []
    fachada = material_ladrillo('Fachada' + str(color), base=color,
                                escala=3.2)
    partes.append(caja('Cuerpo', (0, 0, alto / 2), (ancho / 2, fondo / 2, alto / 2),
                       material=fachada, bevel=0.03))
    partes.append(caja('Zocalo', (0, 0, 0.22), (ancho / 2 + 0.05, fondo / 2 + 0.05, 0.22),
                       (0.45, 0.4, 0.38), bevel=0.02))
    partes.append(caja('Cornisa', (0, 0, alto + 0.06),
                       (ancho / 2 + 0.09, fondo / 2 + 0.09, 0.07),
                       (0.94, 0.9, 0.84), bevel=0.02))
    # Frontón escalonado (silueta europea del reel)
    for i in range(3):
        w = ancho / 2 * (1 - i * 0.26)
        partes.append(caja('Fronton', (0, -fondo / 2 + 0.12, alto + 0.32 + i * 0.34),
                           (w, 0.13, 0.18), material=fachada, bevel=0.02))
    # Techo a dos aguas con tejas procedurales
    tejas = material_ladrillo('Tejas', base=(0.3, 0.32, 0.45),
                              mortero=(0.2, 0.2, 0.28), escala=9.0)
    for lado in (-1, 1):
        partes.append(caja('Techo', (0, lado * fondo / 4, alto + 0.52),
                           (ancho / 2 + 0.12, fondo / 3.1, 0.06),
                           material=tejas, rot=(lado * math.radians(38), 0, 0),
                           bevel=0.02))
    partes.append(caja('Chimenea', (ancho * 0.28, 0.2, alto + 0.95),
                       (0.16, 0.16, 0.42), material=fachada, bevel=0.02))
    partes.append(caja('SombreroChimenea', (ancho * 0.28, 0.2, alto + 1.4),
                       (0.22, 0.22, 0.06), (0.4, 0.36, 0.34), bevel=0.015))
    # Ventanas en retícula con marcos
    filas = max(1, int((alto - 1.2) // 1.05))
    cols = max(2, int(ancho // 0.85))
    for f in range(filas):
        for c in range(cols):
            vx = -ancho / 2 + (c + 0.5) * ancho / cols
            vz = 1.35 + f * 1.05
            if vz < alto - 0.35:
                partes += ventana(vx, -fondo / 2 - 0.01, vz,
                                  encendida=random.random() < 0.35)
    # Puerta con marco, escalón y farol
    partes.append(caja('MarcoPuerta', (0, -fondo / 2 - 0.02, 0.62),
                       (0.34, 0.05, 0.64), (0.94, 0.9, 0.84), bevel=0.015))
    partes.append(caja('Puerta', (0, -fondo / 2 - 0.045, 0.6),
                       (0.28, 0.03, 0.58), (0.16, 0.3, 0.42), bevel=0.012))
    partes.append(esfera('Pomo', (0.18, -fondo / 2 - 0.1, 0.62),
                         (0.035, 0.035, 0.035), (0.95, 0.75, 0.25)))
    partes.append(caja('Escalon', (0, -fondo / 2 - 0.22, 0.07),
                       (0.45, 0.22, 0.07), (0.6, 0.56, 0.5), bevel=0.015))
    if tienda:
        for i in range(7):  # toldo a rayas
            col = (0.85, 0.2, 0.2) if i % 2 else (0.96, 0.94, 0.9)
            partes.append(caja('Toldo', (-ancho / 2 + 0.18 + i * ancho / 7,
                               -fondo / 2 - 0.42, 1.32),
                               (ancho / 14, 0.45, 0.025), col,
                               rot=(math.radians(-24), 0, 0), bevel=0.008))
        partes.append(caja('Escaparate', (0, -fondo / 2 - 0.03, 0.62),
                           (ancho / 2 - 0.25, 0.025, 0.5),
                           material=material_cristal(), bevel=0.01))
    return emparentar(partes, raiz)

def hangar(x, y, ancho=5.0, alto=3.2, fondo=4.0, rot_z=0, rotulo=None,
           color=(0.45, 0.48, 0.36)):
    """Hangar abovedado con costillas, puerta oscura y letrero con
    bombillas (los hangares rotulados del reel)."""
    raiz = raiz_vacia('Hangar', (x, y, 0), rot_z)
    partes = [caja('Muros', (0, 0, alto * 0.32), (ancho / 2, fondo / 2, alto * 0.32),
                   color, bevel=0.04)]
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=ancho / 2,
                                        depth=fondo, location=(0, 0, alto * 0.62),
                                        rotation=(math.radians(90), 0, 0))
    boveda = bpy.context.object; boveda.name = 'Boveda'
    boveda.scale = (1, 1, 0.62)
    detalle_geometria(boveda, bevel=0, subdiv=1)
    boveda.data.materials.append(material_pbr('BovedaMat' + str(color),
                                 tuple(c * 0.8 for c in color),
                                 variacion=0.25, escala_ruido=8.0, bump=0.4))
    partes.append(boveda)
    for i in range(5):  # costillas del arco
        bpy.ops.mesh.primitive_torus_add(
            major_radius=ancho / 2 + 0.03, minor_radius=0.045,
            major_segments=32, minor_segments=10,
            location=(0, -fondo / 2 + i * fondo / 4, alto * 0.62),
            rotation=(0, 0, 0))
        costilla = bpy.context.object; costilla.name = 'Costilla'
        costilla.scale = (1, 1, 0.62)
        costilla.data.materials.append(material_pbr('AceroOscuro',
                                       (0.16, 0.17, 0.2), metalico=0.6,
                                       rugosidad=0.45))
        partes.append(costilla)
    partes.append(caja('PuertaHangar', (0, -fondo / 2 - 0.03, alto * 0.42),
                       (ancho * 0.34, 0.05, alto * 0.42), (0.05, 0.05, 0.07),
                       bevel=0.03))
    if rotulo:
        partes += letrero_bombillas(rotulo, (0, -fondo / 2 - 0.35, alto + 0.55),
                                    ancho=ancho * 0.72)
    return emparentar(partes, raiz)

# ---------------------------------------------------------------- vegetación densa
def arbol(x, y, escala=1.0, tipo='frondoso', color=None):
    """Árbol con tronco ramificado y copa irregular desplazada.
    tipo: frondoso | pino | otono. Nada de cono pelado."""
    raiz = raiz_vacia('Arbol', (x, y, 0), random.uniform(0, math.tau))
    partes = []
    tronco_mat = material_pbr('Corteza', (0.36, 0.25, 0.17),
                              variacion=0.4, escala_ruido=16.0, bump=0.7)
    partes.append(cilindro('Tronco', (0, 0, 0.55 * escala), 0.11 * escala,
                           1.1 * escala, material=tronco_mat))
    for a in (0.6, 2.4, 4.2):  # ramas
        partes.append(cilindro('Rama', (math.cos(a) * 0.28 * escala,
                               math.sin(a) * 0.28 * escala, 1.25 * escala),
                               0.045 * escala, 0.8 * escala,
                               material=tronco_mat,
                               rot=(math.radians(48) * math.sin(a),
                                    math.radians(48) * math.cos(a), 0)))
    if tipo == 'pino':
        col = color or random.choice(VERDES)
        for i in range(4):  # pisos de copa con nieve opcional arriba
            r = (0.85 - i * 0.17) * escala
            partes.append(cono('CopaPino', (0, 0, (1.15 + i * 0.62) * escala),
                               r, 1.15 * escala, col, vertices=28,
                               irregular=0.09 * escala))
    else:
        paleta = OTONO if tipo == 'otono' else VERDES
        for dx, dy, dz, r in ((0, 0, 1.95, 0.78), (-0.5, 0.15, 1.6, 0.55),
                              (0.5, -0.1, 1.65, 0.58), (0.1, 0.45, 1.7, 0.5),
                              (-0.15, -0.45, 1.75, 0.52)):
            partes.append(esfera('Copa', (dx * escala, dy * escala, dz * escala),
                                 (r * escala, r * escala, r * 0.9 * escala),
                                 color or random.choice(paleta),
                                 irregular=0.14 * escala))
    raiz.scale = (escala, escala, escala)
    return emparentar(partes, raiz)

def bosque(n=260, centro=(0, 14), ancho=46, fondo=16, tipo='pino'):
    """Bosque DENSO instanciado: cientos de árboles en capas, como el
    fondo del reel. Copias enlazadas (misma malla) para render viable."""
    base = arbol(0, 0, 1.0, tipo)
    copias = []
    for _ in range(n):
        x = centro[0] + random.uniform(-ancho / 2, ancho / 2)
        y = centro[1] + random.uniform(-fondo / 2, fondo / 2)
        s = random.uniform(0.8, 1.9)
        copia = base.copy()
        bpy.context.collection.objects.link(copia)
        copia.location = (x, y, 0)
        copia.rotation_euler = (0, 0, random.uniform(0, math.tau))
        copia.scale = (s, s, s * random.uniform(0.9, 1.25))
        copias.append(copia)
    base.location = (centro[0], centro[1], -50)  # base fuera de cuadro
    return copias

def arbusto(x, y, escala=1.0, color=None):
    return esfera('Arbusto', (x, y, 0.32 * escala),
                  (0.5 * escala, 0.45 * escala, 0.36 * escala),
                  color or random.choice(VERDES + OTONO),
                  irregular=0.12 * escala)

def roca(x, y, escala=1.0):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=0.5 * escala,
                                          location=(x, y, 0.22 * escala))
    o = bpy.context.object; o.name = 'Roca'
    o.scale = (1, random.uniform(0.7, 1.1), random.uniform(0.55, 0.8))
    o.rotation_euler = (0, 0, random.uniform(0, math.tau))
    detalle_geometria(o, bevel=0, subdiv=1)
    desplazar(o, fuerza=0.14 * escala, escala=0.5)
    o.data.materials.append(material_pbr('Piedra', (0.52, 0.5, 0.48),
                            variacion=0.35, escala_ruido=12.0, bump=0.6))
    return o

def hierba_y_flores(n=500, centro=(0, 0), radio=11):
    """Scatter de suelo: matas de hierba y flores instanciadas.
    El suelo del reel nunca está vacío entre objetos."""
    matas = []
    for _ in range(n):
        a = random.uniform(0, math.tau); r = radio * math.sqrt(random.random())
        x, y = centro[0] + r * math.cos(a), centro[1] + r * math.sin(a)
        if random.random() < 0.82:
            matas.append(cono('Hierba', (x, y, 0.11), 0.09, 0.24,
                              random.choice(VERDES), vertices=10,
                              irregular=0.03))
        else:
            matas.append(esfera('Flor', (x, y, 0.16), (0.055, 0.055, 0.055),
                                random.choice(OTONO + [(0.95, 0.5, 0.75),
                                                       (0.96, 0.94, 0.9)])))
    return matas

# ---------------------------------------------------------------- calle y props
def farola(x, y, encendida=True, alto=2.6):
    raiz = raiz_vacia('Farola', (x, y, 0))
    acero = material_pbr('AceroFarola', (0.14, 0.15, 0.18), metalico=0.65,
                         rugosidad=0.4)
    partes = [cilindro('Base', (0, 0, 0.16), 0.14, 0.32, material=acero),
              cilindro('Poste', (0, 0, alto / 2), 0.045, alto, material=acero),
              cilindro('Cuello', (0, 0, alto - 0.12), 0.09, 0.1, material=acero)]
    foco = (material_emisivo('FocoEncendido', (1.0, 0.85, 0.55), 4.0)
            if encendida else material_cristal())
    partes.append(esfera('Globo', (0, 0, alto + 0.14), (0.17, 0.17, 0.19),
                         material=foco))
    partes.append(cono('SombreroFarola', (0, 0, alto + 0.4), 0.24, 0.18,
                       material=acero, vertices=24))
    if encendida:
        bpy.ops.object.light_add(type='POINT', location=(x, y, alto + 0.14))
        luz = bpy.context.object
        luz.data.energy = 14; luz.data.color = (1.0, 0.82, 0.55)
        luz.data.shadow_soft_size = 0.35
        partes.append(luz)
    return emparentar(partes, raiz)

def guirnalda(p0, p1, bombillas=14, caida=0.55):
    """Guirnalda de luces en catenaria con bombillas emisivas."""
    partes = []
    for i in range(bombillas + 1):
        t = i / bombillas
        x = p0[0] + (p1[0] - p0[0]) * t
        y = p0[1] + (p1[1] - p0[1]) * t
        z = p0[2] + (p1[2] - p0[2]) * t - caida * 4 * t * (1 - t)
        partes.append(esfera('Bombilla', (x, y, z), (0.05, 0.05, 0.065),
                             material=material_emisivo(
                                 'BombillaLuz', (1.0, 0.86, 0.58), 3.5)))
    return partes

def banderines(p0, p1, n=12, caida=0.4):
    partes = []
    for i in range(n):
        t = (i + 0.5) / n
        x = p0[0] + (p1[0] - p0[0]) * t
        y = p0[1] + (p1[1] - p0[1]) * t
        z = p0[2] + (p1[2] - p0[2]) * t - caida * 4 * t * (1 - t)
        partes.append(cono('Banderin', (x, y, z - 0.14), 0.16, 0.3,
                           random.choice(ROPAS), vertices=4))
        partes[-1].rotation_euler = (math.pi, 0, random.uniform(-0.2, 0.2))
        partes[-1].scale = (1, 0.12, 1)
    return partes

def banco(x, y, rot_z=0):
    raiz = raiz_vacia('Banco', (x, y, 0), rot_z)
    madera = material_pbr('MaderaBanco', (0.5, 0.34, 0.2), variacion=0.3,
                          escala_ruido=10.0, bump=0.4)
    partes = []
    for i in range(3):
        partes.append(caja('Liston', (0, -0.16 + i * 0.16, 0.46),
                           (0.85, 0.065, 0.03), material=madera, bevel=0.012))
        partes.append(caja('Respaldo', (0, 0.26, 0.68 + i * 0.17),
                           (0.85, 0.03, 0.065), material=madera,
                           rot=(math.radians(-12), 0, 0), bevel=0.012))
    for sx in (-0.72, 0.72):
        partes.append(caja('PataBanco', (sx, 0, 0.23), (0.05, 0.24, 0.23),
                           (0.15, 0.16, 0.18), bevel=0.015))
    return emparentar(partes, raiz)

def barril(x, y, color=(0.45, 0.3, 0.18)):
    raiz = raiz_vacia('Barril', (x, y, 0))
    partes = [cilindro('CuerpoBarril', (0, 0, 0.42), 0.32, 0.84, color,
                       vertices=28)]
    partes[0].scale = (1, 1, 1)
    for z in (0.14, 0.42, 0.7):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.335, minor_radius=0.022,
                                         major_segments=32, minor_segments=10,
                                         location=(x, y, z))
        aro = bpy.context.object; aro.name = 'AroBarril'
        aro.data.materials.append(material_pbr('Hierro', (0.2, 0.2, 0.22),
                                  metalico=0.7, rugosidad=0.4))
        partes.append(aro)
    return emparentar(partes, raiz)

def caja_madera(x, y, escala=0.55, rot_z=0):
    raiz = raiz_vacia('CajaMadera', (x, y, 0), rot_z)
    madera = material_pbr('MaderaCaja', (0.62, 0.45, 0.28), variacion=0.3,
                          escala_ruido=9.0, bump=0.4)
    partes = [caja('Cajon', (0, 0, escala / 2), (escala / 2,) * 3,
                   material=madera, bevel=0.02)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            partes.append(caja('Esquinero', (sx * escala / 2, sy * escala / 2,
                               escala / 2), (0.045, 0.045, escala / 2),
                               material=madera, bevel=0.01))
    return emparentar(partes, raiz)

def carro(x, y, rot_z=0, color=(0.75, 0.2, 0.18)):
    """Carro completo: carrocería redondeada, cabina de cristal,
    ruedas con rin, faros emisivos, parrilla, espejos, placa."""
    raiz = raiz_vacia('Carro', (x, y, 0), rot_z)
    pintura = material_pbr('Pintura' + str(color), color, rugosidad=0.28,
                           metalico=0.25, variacion=0.05)
    partes = [caja('Carroceria', (0, 0, 0.48), (0.82, 1.85, 0.34),
                   material=pintura, bevel=0.14, subdiv=1),
              caja('Cabina', (0, -0.12, 0.92), (0.72, 0.95, 0.32),
                   material=material_cristal(), bevel=0.13, subdiv=1),
              caja('Techo', (0, -0.12, 1.26), (0.66, 0.88, 0.07),
                   material=pintura, bevel=0.05)]
    for sx in (-0.78, 0.78):
        for sy in (-1.25, 1.25):
            rueda = cilindro('Rueda', (sx, sy, 0.36), 0.36, 0.24,
                             (0.08, 0.08, 0.09), rot=(0, math.radians(90), 0),
                             vertices=32)
            rin = cilindro('Rin', (sx * 1.02, sy, 0.36), 0.19, 0.26,
                           (0.75, 0.76, 0.8), rot=(0, math.radians(90), 0),
                           vertices=24)
            partes += [rueda, rin]
    for sx in (-0.52, 0.52):
        partes.append(esfera('Faro', (sx, -1.86, 0.58), (0.17, 0.07, 0.12),
                             material=material_emisivo('FaroLuz',
                                     (1.0, 0.92, 0.7), 2.5)))
        partes.append(caja('Espejo', (sx * 1.62, -0.95, 0.95),
                           (0.09, 0.05, 0.09), material=pintura, bevel=0.03))
    partes.append(caja('Parrilla', (0, -1.88, 0.4), (0.42, 0.04, 0.14),
                       (0.12, 0.12, 0.14), bevel=0.02))
    partes.append(caja('Placa', (0, -1.9, 0.22), (0.26, 0.02, 0.08),
                       (0.95, 0.8, 0.2), bevel=0.01))
    return emparentar(partes, raiz)

def carretera(y0=-22, y1=22, ancho=3.6, x=0):
    partes = [caja('Asfalto', (x, (y0 + y1) / 2, 0.03),
                   (ancho / 2, (y1 - y0) / 2, 0.03),
                   material=material_suelo('AsfaltoMat', 'asfalto'),
                   bevel=0.01)]
    for lado in (-1, 1):  # aceras de adoquín + bordillo
        partes.append(caja('Acera', (x + lado * (ancho / 2 + 0.55),
                           (y0 + y1) / 2, 0.07), (0.55, (y1 - y0) / 2, 0.07),
                           material=material_suelo('AceraMat', 'adoquin'),
                           bevel=0.015))
    for yy in range(int(y0), int(y1), 2):
        partes.append(caja('Linea', (x, yy, 0.075), (0.09, 0.62, 0.012),
                           (0.95, 0.9, 0.62), bevel=0.005))
    return partes

def plaza(centro=(0, 0), radio=5.5):
    """Plaza circular de adoquín con césped, borde y fuente de chorros
    (la plaza del reel, con sus chorros y brillo de agua)."""
    partes = []
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radio, depth=0.12,
                                        location=(centro[0], centro[1], 0.06))
    base = bpy.context.object; base.name = 'PlazaAdoquin'
    detalle_geometria(base, bevel=0.03, segmentos=3)
    base.data.materials.append(material_suelo('PlazaMat', 'adoquin'))
    partes.append(base)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radio * 0.72,
                                        depth=0.16,
                                        location=(centro[0], centro[1], 0.1))
    cesped = bpy.context.object; cesped.name = 'CespedPlaza'
    detalle_geometria(cesped, bevel=0.04, segmentos=3)
    cesped.data.materials.append(material_suelo('CespedMat', 'cesped'))
    partes.append(cesped)
    agua = material_pbr('AguaChorro', (0.75, 0.88, 1.0), rugosidad=0.1,
                        variacion=0.05, emision=(0.8, 0.9, 1.0),
                        fuerza_emision=0.7)
    for i in range(16):
        a = i / 16 * math.tau
        cx = centro[0] + math.cos(a) * radio * 0.86
        cy = centro[1] + math.sin(a) * radio * 0.86
        partes.append(cilindro('Boquilla', (cx, cy, 0.22), 0.07, 0.3,
                               (0.8, 0.82, 0.85), vertices=16))
        partes.append(cono('Chorro', (cx, cy, 0.85), 0.09, 1.0,
                           material=agua, vertices=16))
        partes.append(esfera('Espuma', (cx, cy, 1.38), (0.13, 0.13, 0.1),
                             material=agua))
    return partes

# ---------------------------------------------------------------- letreros con el dato
def letrero(texto, loc, ancho=4.6, color_fondo=(0.98, 0.95, 0.88),
            color_texto=(0.85, 0.1, 0.1), rot_z=0):
    """Valla completa: marco de madera, panel, patas, focos arriba y
    EL DATO en grande. Objeto físico del mundo, como en el reel."""
    raiz = raiz_vacia('Valla', loc, rot_z)
    madera = material_pbr('MaderaValla', (0.45, 0.3, 0.18), variacion=0.3,
                          escala_ruido=9.0, bump=0.4)
    alto = ancho * 0.56
    partes = [caja('MarcoValla', (0, 0, 0), (ancho / 2 + 0.09, 0.09, alto / 2 + 0.09),
                   material=madera, bevel=0.03),
              caja('Panel', (0, -0.055, 0), (ancho / 2, 0.05, alto / 2),
                   color_fondo, bevel=0.02)]
    for dx in (-ancho * 0.36, ancho * 0.36):
        partes.append(caja('PataValla', (dx, 0.05, -alto * 0.85),
                           (0.09, 0.09, alto * 0.55), material=madera,
                           bevel=0.02))
    for i in range(3):  # focos sobre la valla
        fx = -ancho * 0.32 + i * ancho * 0.32
        partes.append(cilindro('BrazoFoco', (fx, -0.18, alto / 2 + 0.16),
                               0.03, 0.4, (0.15, 0.15, 0.17),
                               rot=(math.radians(70), 0, 0), vertices=12))
        partes.append(esfera('FocoValla', (fx, -0.34, alto / 2 + 0.24),
                             (0.09, 0.09, 0.09),
                             material=material_emisivo('FocoVallaLuz',
                                     (1.0, 0.9, 0.68), 3.0)))
    bpy.ops.object.text_add(location=(0, -0.14, 0),
                            rotation=(math.radians(90), 0, 0))
    t = bpy.context.object; t.name = 'TextoValla'; t.data.body = texto
    t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'
    t.data.size = ancho * 0.3; t.data.extrude = 0.035
    t.data.bevel_depth = 0.008; t.data.bevel_resolution = 3
    t.data.materials.append(material_pbr('TextoMat' + texto, color_texto,
                            rugosidad=0.5, variacion=0.04))
    partes.append(t)
    return emparentar(partes, raiz)

def letrero_bombillas(texto, loc, ancho=4.0, rot_z=0):
    """Letrero de marquesina: panel oscuro, borde dorado y fila de
    bombillas emisivas alrededor (bloom en el compositor)."""
    raiz = raiz_vacia('Marquesina', loc, rot_z)
    alto = ancho * 0.42
    partes = [caja('PanelMarquesina', (0, 0, 0), (ancho / 2, 0.1, alto / 2),
                   (0.07, 0.09, 0.16), bevel=0.04),
              caja('BordeDorado', (0, -0.06, 0), (ancho / 2 - 0.12, 0.03,
                   alto / 2 - 0.12), (0.95, 0.75, 0.3), bevel=0.02),
              caja('FondoTexto', (0, -0.085, 0), (ancho / 2 - 0.2, 0.02,
                   alto / 2 - 0.2), (0.07, 0.09, 0.16), bevel=0.015)]
    bombilla = material_emisivo('BombillaMarquesina', (1.0, 0.88, 0.6), 4.0)
    n_x = max(6, int(ancho / 0.42))
    for i in range(n_x + 1):
        bx = -ancho / 2 + i * ancho / n_x
        for bz in (-alto / 2, alto / 2):
            partes.append(esfera('Bombilla', (bx, -0.13, bz),
                                 (0.055, 0.055, 0.055), material=bombilla))
    bpy.ops.object.text_add(location=(0, -0.16, 0),
                            rotation=(math.radians(90), 0, 0))
    t = bpy.context.object; t.name = 'TextoMarquesina'; t.data.body = texto
    t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'
    t.data.size = alto * 0.52; t.data.extrude = 0.03
    t.data.bevel_depth = 0.006
    t.data.materials.append(material_emisivo('TextoMarquesinaMat',
                            (1.0, 0.92, 0.7), 1.2))
    partes.append(t)
    return emparentar(partes, raiz)

# ---------------------------------------------------------------- gente
def figurita(x, y, rot_z=0, escala=1.0):
    """Persona de multitud CON detalle legible: pelo/sombrero, brazos,
    piernas separadas, zapatos, ropa variada. Lejos puede ser simple,
    pero nunca una cápsula de un solo color."""
    raiz = raiz_vacia('Persona', (x, y, 0), rot_z)
    piel = random.choice(PIELES); ropa = random.choice(ROPAS)
    pantalon = random.choice(ROPAS)
    partes = [esfera('Cabeza', (0, 0, 0.82), (0.155, 0.145, 0.165), piel)]
    estilo = random.random()
    if estilo < 0.45:  # pelo
        partes.append(esfera('Pelo', (0, 0.03, 0.9), (0.165, 0.155, 0.14),
                             random.choice([(0.1, 0.08, 0.06),
                                            (0.35, 0.22, 0.12),
                                            (0.75, 0.6, 0.35),
                                            (0.8, 0.8, 0.8)])))
    elif estilo < 0.8:  # gorra/sombrero
        col = random.choice(ROPAS)
        partes.append(esfera('Gorra', (0, 0, 0.92), (0.17, 0.16, 0.1), col))
        partes.append(caja('Visera', (0, -0.19, 0.88), (0.13, 0.09, 0.018),
                           col, bevel=0.008))
    partes.append(caja('Torso', (0, 0, 0.5), (0.17, 0.115, 0.24), ropa,
                       bevel=0.055, subdiv=1))
    for sx in (-0.22, 0.22):  # brazos con manos
        partes.append(cilindro('Brazo', (sx, 0, 0.52), 0.045, 0.42, ropa,
                               rot=(0, math.radians(9 if sx > 0 else -9), 0),
                               vertices=14))
        partes.append(esfera('Mano', (sx * 1.12, 0, 0.3), (0.05, 0.05, 0.055),
                             piel))
    for sx in (-0.085, 0.085):  # piernas y zapatos
        partes.append(cilindro('Pierna', (sx, 0, 0.17), 0.06, 0.34, pantalon,
                               vertices=14))
        partes.append(caja('Zapato', (sx, -0.045, 0.035), (0.065, 0.11, 0.035),
                           random.choice([(0.95, 0.95, 0.95),
                                          (0.12, 0.12, 0.14)]), bevel=0.015))
    raiz.scale = (escala, escala, escala)
    return emparentar(partes, raiz)

def multitud(n=320, centro=(0, 0), radio=6.5, escala=1.0):
    """Multitud densa (cientos). El reel llena el cuadro de gente;
    50 figuritas se ven pobres, 300+ se ven como evento."""
    return [figurita(centro[0] + random.uniform(-radio, radio),
                     centro[1] + random.uniform(-radio, radio) * 0.72,
                     random.uniform(0, math.tau),
                     escala * random.uniform(0.92, 1.05))
            for _ in range(n)]

DIGITOS = {
 '0': ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
 '1': ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
 '2': ["01110", "10001", "00001", "00010", "00100", "01000", "11111"],
 '3': ["11111", "00010", "00100", "00010", "00001", "10001", "01110"],
 '4': ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
 '5': ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
 '6': ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
 '7': ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
 '8': ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
 '9': ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
 '+': ["00000", "00100", "00100", "01110", "00100", "00100", "00000"],
 '%': ["11001", "11010", "00010", "00100", "01000", "01011", "10011"],
}

def cifra_con_gente(texto, centro=(0, 0), paso=0.5):
    """La multitud forma la cifra en el suelo; revelar en cenital.
    Cada punto lleva 2-3 personas para que el trazo se vea sólido."""
    gente = []
    x0 = centro[0] - len(texto) * 6 * paso / 2
    for i, ch in enumerate(texto):
        for fila, linea in enumerate(DIGITOS.get(ch, DIGITOS['0'])):
            for col, bit in enumerate(linea):
                if bit == '1':
                    for _ in range(random.randint(2, 3)):
                        gente.append(figurita(
                            x0 + (i * 6 + col) * paso + random.uniform(-0.14, 0.14),
                            centro[1] + (6 - fila) * paso + random.uniform(-0.14, 0.14),
                            random.uniform(0, math.tau), 0.92))
    return gente

# ---------------------------------------------------------------- mundo completo
def poblar_mundo(centro=(0, 0), radio=12, arboles=40, props=36):
    """Relleno obligatorio de densidad: árboles, arbustos, rocas,
    farolas, bancos, barriles, cajas y hierba alrededor del set.
    Si el cuadro tiene huecos vacíos, falta poblar_mundo()."""
    hechos = []
    for _ in range(arboles):
        a = random.uniform(0, math.tau); r = radio * random.uniform(0.55, 1.25)
        hechos.append(arbol(centro[0] + r * math.cos(a),
                            centro[1] + r * math.sin(a),
                            random.uniform(0.8, 1.5),
                            random.choice(['frondoso', 'pino', 'otono'])))
    for _ in range(props):
        a = random.uniform(0, math.tau); r = radio * random.uniform(0.3, 1.05)
        x, y = centro[0] + r * math.cos(a), centro[1] + r * math.sin(a)
        hechos.append(random.choice([
            lambda: arbusto(x, y, random.uniform(0.7, 1.4)),
            lambda: roca(x, y, random.uniform(0.5, 1.3)),
            lambda: banco(x, y, random.uniform(0, math.tau)),
            lambda: barril(x, y),
            lambda: caja_madera(x, y, random.uniform(0.4, 0.8),
                                random.uniform(0, math.tau)),
        ])())
    for i in range(8):
        a = i / 8 * math.tau
        hechos.append(farola(centro[0] + math.cos(a) * radio * 0.8,
                             centro[1] + math.sin(a) * radio * 0.8))
    hierba_y_flores(420, centro, radio)
    return hechos
