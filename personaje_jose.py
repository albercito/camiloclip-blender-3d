"""Jose humano DETALLADO, parecido a Jose, para el mundo-diorama.

Nada de muñeco de esferas peladas: ojos con blanco/iris/brillo, pelo
en mechones, gorra con paneles/costuras/botón/visera curva y P en
relieve, camiseta con cuello y mangas, brazos con codo, manos con
dedos, reloj con caja/pantalla/corona, cadena de eslabones de oro
metálico con cruz, pantalón con bolsillos y zapatos con suela/cordones.
Piel con SSS, tela con ruido procedural, oro metálico real.

Dos tamaños del mismo asset: Jose héroe (gancho/cierre, voto A/B) y
Jose en el mundo (dentro del diorama). Ajusta PIEL/PELO/rasgos según
la foto que Jose adjunte la primera vez; guárdalo como asset y
reutilízalo consistente entre escenas y videos. Personaje original
de CamiloClip: nunca copies personajes de otro creador.
Uso: blender --background --python scripts/personaje_jose.py
"""
import bpy, math
from blender_scene import material_pbr, detalle_geometria, desplazar

PIEL = (0.72, 0.5, 0.36)    # ajustar según foto de Jose
PELO = (0.09, 0.07, 0.06)
ROJO = (0.82, 0.07, 0.1); NEGRO = (0.05, 0.05, 0.06)
ORO = (1.0, 0.76, 0.28); BLANCO = (0.97, 0.97, 0.97)
JEAN = (0.16, 0.22, 0.45)

def _piel():
    return material_pbr('PielJose', PIEL, rugosidad=0.55, variacion=0.08,
                        escala_ruido=18.0, bump=0.12, sss=0.35)

def _tela(nombre, color):
    return material_pbr(nombre, color, rugosidad=0.92, variacion=0.16,
                        escala_ruido=26.0, bump=0.35)

def esfera(nombre, loc, escala, color=None, material=None, irregular=0.0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=28,
                                         location=loc)
    o = bpy.context.object; o.name = nombre; o.scale = escala
    detalle_geometria(o, bevel=0, subdiv=1)
    if irregular:
        desplazar(o, fuerza=irregular, escala=0.5)
    o.data.materials.append(material or material_pbr(
        nombre + 'Mat' + str(color), color, variacion=0.1))
    return o

def caja(nombre, loc, escala, color=None, material=None, rot=(0, 0, 0),
         bevel=0.03):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = nombre; o.scale = escala
    detalle_geometria(o, bevel=min(bevel, min(escala) * 0.45),
                      segmentos=4, subdiv=1)
    o.data.materials.append(material or material_pbr(
        nombre + 'Mat' + str(color), color, variacion=0.12))
    return o

def capsula(nombre, loc, radio, largo, color=None, material=None,
            rot=(0, 0, 0)):
    """Extremidad redondeada: cilindro de muchos segmentos + tapas."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=radio,
                                        depth=largo, location=loc,
                                        rotation=rot)
    o = bpy.context.object; o.name = nombre
    detalle_geometria(o, bevel=radio * 0.55, segmentos=4, subdiv=1)
    o.data.materials.append(material or material_pbr(
        nombre + 'Mat' + str(color), color, variacion=0.1))
    return o

def mano(x, y, z, piel):
    partes = [esfera('Palma', (x, y, z), (0.085, 0.045, 0.1), material=piel)]
    for i, dx in enumerate((-0.055, -0.02, 0.015, 0.05)):
        partes.append(capsula('Dedo', (x + dx, y - 0.01, z - 0.13),
                              0.017, 0.09 - abs(i - 1.5) * 0.012,
                              material=piel))
    partes.append(capsula('Pulgar', (x + (0.085 if x < 0 else -0.085),
                           y - 0.03, z - 0.05), 0.019, 0.07, material=piel,
                          rot=(0, math.radians(35 if x < 0 else -35), 0)))
    return partes

def jose(escala=1.0, nombre='Jose'):
    """escala 1 = héroe (~1.9 m); ~0.55 = Jose dentro del diorama."""
    raiz = bpy.data.objects.new(nombre, None)
    bpy.context.collection.objects.link(raiz)
    piel = _piel()
    pelo_mat = material_pbr('PeloJose', PELO, rugosidad=0.6, variacion=0.25,
                            escala_ruido=30.0, bump=0.5)
    gorra_mat = _tela('GorraRoja', ROJO)
    partes = []

    # ---- cabeza y cara
    partes.append(esfera('Cabeza', (0, 0, 1.56), (0.39, 0.37, 0.41),
                         material=piel))
    partes.append(esfera('Mandibula', (0, -0.06, 1.36), (0.3, 0.3, 0.24),
                         material=piel))
    partes.append(capsula('Cuello', (0, 0, 1.22), 0.13, 0.2, material=piel))
    for x in (-0.14, 0.14):  # ojos completos: blanco, iris, pupila, brillo
        partes.append(esfera('OjoBlanco', (x, -0.345, 1.6),
                             (0.062, 0.035, 0.075), BLANCO))
        partes.append(esfera('Iris', (x, -0.375, 1.6), (0.034, 0.02, 0.042),
                             (0.25, 0.14, 0.07)))
        partes.append(esfera('Pupila', (x, -0.392, 1.6), (0.018, 0.012, 0.024),
                             NEGRO))
        partes.append(esfera('BrilloOjo', (x + 0.014, -0.402, 1.625),
                             (0.009, 0.006, 0.011),
                             material=material_pbr('Brillo', BLANCO,
                                     emision=BLANCO, fuerza_emision=1.5)))
        partes.append(caja('Ceja', (x, -0.365, 1.71), (0.085, 0.022, 0.024),
                           material=pelo_mat, rot=(0, 0, math.radians(
                               -6 if x < 0 else 6)), bevel=0.012))
        partes.append(esfera('Oreja', (x * 2.75, 0.01, 1.56),
                             (0.055, 0.08, 0.1), material=piel))
        partes.append(esfera('OrejaInterna', (x * 2.85, -0.01, 1.56),
                             (0.03, 0.05, 0.06),
                             material=material_pbr('PielSombra',
                                     tuple(c * 0.8 for c in PIEL), sss=0.3)))
    partes.append(esfera('Nariz', (0, -0.4, 1.5), (0.055, 0.07, 0.085),
                         material=piel))
    for x in (-0.032, 0.032):  # fosas
        partes.append(esfera('Fosa', (x, -0.435, 1.455), (0.014, 0.01, 0.012),
                             (0.3, 0.18, 0.14)))
    # Boca con labios y dientes (sonrisa)
    partes.append(caja('Dientes', (0, -0.375, 1.355), (0.085, 0.025, 0.032),
                       BLANCO, bevel=0.012))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.085, minor_radius=0.02,
                                     major_segments=28, minor_segments=12,
                                     location=(0, -0.37, 1.39),
                                     rotation=(math.radians(90), 0, 0))
    labio = bpy.context.object; labio.name = 'Labios'; labio.scale = (1, 1, 0.55)
    labio.data.materials.append(material_pbr('LabiosMat', (0.55, 0.22, 0.2),
                                rugosidad=0.45, sss=0.25))
    partes.append(labio)

    # ---- pelo en mechones bajo la gorra
    for a in range(9):
        ang = math.radians(-70 + a * 32)
        partes.append(esfera('Mechon', (math.sin(ang) * 0.36,
                             math.cos(ang) * 0.33, 1.78 - abs(a - 4) * 0.02),
                             (0.13, 0.12, 0.16), material=pelo_mat,
                             irregular=0.03))
    partes.append(esfera('PeloNuca', (0, 0.3, 1.62), (0.34, 0.16, 0.3),
                         material=pelo_mat, irregular=0.04))

    # ---- gorra roja con paneles, costuras, botón y visera curva
    partes.append(esfera('Gorra', (0, 0.03, 1.82), (0.425, 0.405, 0.3),
                         material=gorra_mat))
    for a in (-50, -18, 18, 50):  # costuras de panel
        ang = math.radians(a)
        partes.append(capsula('CosturaGorra',
                              (math.sin(ang) * 0.4, -math.cos(ang) * 0.36 + 0.03,
                               1.92), 0.008, 0.34,
                              material=_tela('GorraOscura',
                                             tuple(c * 0.72 for c in ROJO)),
                              rot=(math.radians(38), 0, -ang * 0.6)))
    partes.append(esfera('BotonGorra', (0, 0.03, 2.12), (0.05, 0.05, 0.03),
                         material=gorra_mat))
    visera = caja('Visera', (0, -0.5, 1.76), (0.3, 0.22, 0.028),
                  material=gorra_mat, rot=(math.radians(-7), 0, 0),
                  bevel=0.025)
    partes.append(visera)
    bpy.ops.object.text_add(location=(0, -0.415, 1.88),
                            rotation=(math.radians(82), 0, 0))
    p = bpy.context.object; p.name = 'LetraP'; p.data.body = 'P'
    p.data.size = 0.27; p.data.align_x = 'CENTER'; p.data.align_y = 'CENTER'
    p.data.extrude = 0.018; p.data.bevel_depth = 0.005
    p.data.materials.append(_tela('PBordada', BLANCO))
    partes.append(p)

    # ---- torso: camiseta con cuello, mangas y pliegues
    camisa = _tela('Camiseta', (0.94, 0.92, 0.88))
    partes.append(caja('Torso', (0, 0, 0.88), (0.34, 0.23, 0.42),
                       material=camisa, bevel=0.11))
    partes.append(caja('Pecho', (0, -0.05, 1.05), (0.32, 0.22, 0.26),
                       material=camisa, bevel=0.1))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.16, minor_radius=0.035,
                                     major_segments=32, minor_segments=12,
                                     location=(0, -0.02, 1.28),
                                     rotation=(math.radians(90), 0, 0))
    cuello = bpy.context.object; cuello.name = 'CuelloCamiseta'
    cuello.scale = (1, 1, 0.7); cuello.data.materials.append(camisa)
    partes.append(cuello)
    partes.append(caja('Dobladillo', (0, 0, 0.5), (0.35, 0.24, 0.045),
                       material=camisa, bevel=0.03))

    # ---- cadena de eslabones de oro + cruz
    oro = material_pbr('OroCadena', ORO, rugosidad=0.22, metalico=1.0,
                       variacion=0.03)
    for i in range(17):
        t = i / 16
        ang = math.radians(-78 + t * 156)
        cx = math.sin(ang) * 0.2
        cz = 1.24 - (1 - abs(t - 0.5) * 2) * 0.17
        bpy.ops.mesh.primitive_torus_add(
            major_radius=0.026, minor_radius=0.009, major_segments=16,
            minor_segments=8, location=(cx, -0.21, cz),
            rotation=(math.radians(90), 0, ang))
        eslabon = bpy.context.object; eslabon.name = 'Eslabon'
        eslabon.data.materials.append(oro); partes.append(eslabon)
    partes.append(caja('CruzV', (0, -0.235, 1.0), (0.02, 0.012, 0.075),
                       material=oro, bevel=0.006))
    partes.append(caja('CruzH', (0, -0.235, 1.03), (0.05, 0.012, 0.02),
                       material=oro, bevel=0.006))

    # ---- brazos con manga, codo, antebrazo y mano con dedos
    for lado, sx in (('Izq', -1), ('Der', 1)):
        partes.append(capsula('Manga' + lado, (sx * 0.42, 0, 1.08), 0.13,
                              0.24, material=camisa,
                              rot=(0, math.radians(sx * 14), 0)))
        partes.append(capsula('Brazo' + lado, (sx * 0.47, 0, 0.88), 0.095,
                              0.3, material=piel,
                              rot=(0, math.radians(sx * 8), 0)))
        partes.append(esfera('Codo' + lado, (sx * 0.5, 0, 0.72),
                             (0.085, 0.085, 0.085), material=piel))
        partes.append(capsula('Antebrazo' + lado, (sx * 0.52, 0, 0.56),
                              0.08, 0.28, material=piel))
        partes += mano(sx * 0.53, 0, 0.36, piel)
    # Reloj negro completo en la muñeca izquierda
    partes.append(capsula('CorreaReloj', (-0.52, 0, 0.5), 0.095, 0.07,
                          material=_tela('CorreaNegra', NEGRO)))
    partes.append(caja('CajaReloj', (-0.52, -0.055, 0.5),
                       (0.085, 0.045, 0.105),
                       material=material_pbr('RelojMetal', (0.1, 0.1, 0.12),
                               metalico=0.7, rugosidad=0.3), bevel=0.025))
    partes.append(caja('PantallaReloj', (-0.52, -0.105, 0.5),
                       (0.07, 0.012, 0.09),
                       material=material_pbr('Pantalla', (0.05, 0.12, 0.2),
                               rugosidad=0.1, emision=(0.2, 0.5, 0.9),
                               fuerza_emision=0.8), bevel=0.01))
    partes.append(capsula('CoronaReloj', (-0.625, -0.055, 0.53), 0.02, 0.035,
                          material=material_pbr('CoronaMetal',
                                  (0.6, 0.62, 0.65), metalico=0.9,
                                  rugosidad=0.25),
                          rot=(0, math.radians(90), 0)))

    # ---- pantalón con bolsillos/costuras y zapatos con cordones
    jean = _tela('Jean', JEAN)
    partes.append(caja('Cintura', (0, 0, 0.46), (0.33, 0.23, 0.1),
                       material=jean, bevel=0.05))
    for sx in (-0.16, 0.16):
        partes.append(capsula('Pierna', (sx, 0, 0.26), 0.115, 0.42,
                              material=jean))
        partes.append(caja('Bolsillo', (sx * 1.55, -0.19, 0.44),
                           (0.09, 0.02, 0.11),
                           material=_tela('JeanOscuro',
                                          tuple(c * 0.75 for c in JEAN)),
                           bevel=0.015))
        # zapato: suela, cuerpo, puntera y 3 cordones
        partes.append(caja('Suela', (sx, -0.07, 0.035), (0.13, 0.21, 0.035),
                           BLANCO, bevel=0.025))
        partes.append(caja('Zapato', (sx, -0.05, 0.11), (0.12, 0.19, 0.075),
                           ROJO, bevel=0.05))
        partes.append(esfera('Puntera', (sx, -0.24, 0.09),
                             (0.115, 0.09, 0.07), BLANCO))
        for i in range(3):
            partes.append(capsula('Cordon', (sx, -0.16 + i * 0.055,
                                  0.185 - i * 0.012), 0.011, 0.15, BLANCO,
                                  rot=(0, math.radians(90), 0)))
    for o in partes:
        o.parent = raiz
    raiz.scale = (escala, escala, escala)
    return raiz

if __name__ == '__main__':
    jose(1.0, 'JoseHeroe')
    jose(0.55, 'JoseMundo')
    print('Jose detallado construido (héroe y mundo). '
          'Guárdalo como asset reutilizable.')
