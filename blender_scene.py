"""Escena CamiloClip de ALTA DENSIDAD visual (no low-poly pelado).

El reel de referencia se ve rico por: textura procedural en cada
superficie grande, cientos de instancias, detalle secundario en cada
asset, sombras suaves con AO, niebla pastel, bloom, DOF y motion blur.
Este módulo da esa base: materiales PBR procedurales, geometría con
bevel/subdivisión, luz hora dorada, niebla, compositor y render de
calidad 1080x1920 (Eevee alto o Cycles).
Uso: blender --background --python scripts/blender_scene.py
"""
import bpy, math

# ---------------------------------------------------------------- utilidades
def limpiar():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    for bloque in (bpy.data.meshes, bpy.data.curves, bpy.data.materials):
        for item in list(bloque):
            if item.users == 0:
                bloque.remove(item)

def _set(inp, valor):
    try:
        inp.default_value = valor
    except Exception:
        pass

def detalle_geometria(obj, bevel=0.02, segmentos=4, subdiv=0,
                      suave=True, angulo=math.radians(40)):
    """Bevel real + subdivisión + normales suaves por ángulo.

    Regla de la skill: ningún borde duro de caja pelada llega a cámara.
    subdiv=1-2 en piezas orgánicas/héroe; en arquitectura basta bevel
    de 3-4 segmentos con weighted normal.
    """
    if obj is None or obj.type != 'MESH':
        return obj
    if bevel:
        b = obj.modifiers.new('BevelDetalle', 'BEVEL')
        b.width = bevel; b.segments = segmentos
        b.limit_method = 'ANGLE'
    if subdiv:
        s = obj.modifiers.new('SubdivDetalle', 'SUBSURF')
        s.levels = subdiv; s.render_levels = subdiv
    if suave:
        for p in obj.data.polygons:
            p.use_smooth = True
        try:
            wn = obj.modifiers.new('NormalesPonderadas', 'WEIGHTED_NORMAL')
            wn.keep_sharp = True
        except Exception:
            pass
    return obj

def desplazar(obj, fuerza=0.06, escala=0.7):
    """Ruido procedural sobre la malla: copas, rocas, nieve, terreno.
    Rompe la silueta perfecta de primitiva, clave del aspecto rico."""
    tex = bpy.data.textures.new(obj.name + 'Ruido', type='CLOUDS')
    tex.noise_scale = escala
    d = obj.modifiers.new('Irregularidad', 'DISPLACE')
    d.texture = tex; d.strength = fuerza; d.mid_level = 0.5
    return obj

# ---------------------------------------------------------------- materiales
def material_pbr(nombre, color, rugosidad=0.75, metalico=0.0,
                 variacion=0.16, escala_ruido=6.0, bump=0.25,
                 emision=None, fuerza_emision=0.0, sss=0.0):
    """PBR con variación procedural: NUNCA color plano en superficies
    grandes. Ruido -> mezcla de tono, rugosidad variable y bump."""
    m = bpy.data.materials.get(nombre)
    if m:
        return m
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    nt = m.node_tree; bsdf = nt.nodes['Principled BSDF']
    coord = nt.nodes.new('ShaderNodeTexCoord')
    mapa = nt.nodes.new('ShaderNodeMapping')
    mapa.inputs['Scale'].default_value = (escala_ruido,) * 3
    ruido = nt.nodes.new('ShaderNodeTexNoise')
    ruido.inputs['Scale'].default_value = 5.0
    ruido.inputs['Detail'].default_value = 6.0
    ruido.inputs['Roughness'].default_value = 0.65
    mezcla = nt.nodes.new('ShaderNodeMixRGB'); mezcla.blend_type = 'MULTIPLY'
    mezcla.inputs[0].default_value = variacion
    mezcla.inputs[1].default_value = (*color, 1)
    rampa = nt.nodes.new('ShaderNodeValToRGB')
    rampa.color_ramp.elements[0].color = (0.72, 0.72, 0.72, 1)
    rampa.color_ramp.elements[1].color = (1.08, 1.08, 1.08, 1)
    relieve = nt.nodes.new('ShaderNodeBump')
    relieve.inputs['Strength'].default_value = bump
    relieve.inputs['Distance'].default_value = 0.04
    nt.links.new(coord.outputs['Object'], mapa.inputs['Vector'])
    nt.links.new(mapa.outputs['Vector'], ruido.inputs['Vector'])
    nt.links.new(ruido.outputs['Fac'], rampa.inputs['Fac'])
    nt.links.new(rampa.outputs['Color'], mezcla.inputs[2])
    nt.links.new(mezcla.outputs['Color'], bsdf.inputs['Base Color'])
    nt.links.new(ruido.outputs['Fac'], relieve.inputs['Height'])
    nt.links.new(relieve.outputs['Normal'], bsdf.inputs['Normal'])
    _set(bsdf.inputs['Roughness'], rugosidad)
    _set(bsdf.inputs['Metallic'], metalico)
    if sss:
        _set(bsdf.inputs['Subsurface Weight'], sss)
        try:
            bsdf.inputs['Subsurface Radius'].default_value = (0.6, 0.25, 0.15)
        except Exception:
            pass
    if emision:
        _set(bsdf.inputs['Emission Color'], (*emision, 1))
        _set(bsdf.inputs['Emission Strength'], fuerza_emision)
    return m

def material_mate(nombre, color, rugosidad=0.8):
    """Compatibilidad: ahora también lleva variación procedural leve."""
    return material_pbr(nombre, color, rugosidad=rugosidad, variacion=0.10)

def material_ladrillo(nombre='Ladrillo', base=(0.62, 0.24, 0.16),
                      mortero=(0.82, 0.74, 0.62), escala=4.0):
    """Fachadas y adoquín con textura de ladrillo real (color + bump)."""
    m = bpy.data.materials.get(nombre)
    if m:
        return m
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    nt = m.node_tree; bsdf = nt.nodes['Principled BSDF']
    coord = nt.nodes.new('ShaderNodeTexCoord')
    mapa = nt.nodes.new('ShaderNodeMapping')
    mapa.inputs['Scale'].default_value = (escala, escala, escala)
    ladrillo = nt.nodes.new('ShaderNodeTexBrick')
    ladrillo.inputs['Color1'].default_value = (*base, 1)
    ladrillo.inputs['Color2'].default_value = (
        min(base[0] * 1.25, 1), base[1] * 0.85, base[2] * 0.8, 1)
    ladrillo.inputs['Mortar'].default_value = (*mortero, 1)
    ladrillo.inputs['Scale'].default_value = 5.0
    ladrillo.inputs['Mortar Size'].default_value = 0.012
    ladrillo.inputs['Brick Width'].default_value = 0.42
    ladrillo.inputs['Row Height'].default_value = 0.16
    relieve = nt.nodes.new('ShaderNodeBump')
    relieve.inputs['Strength'].default_value = 0.5
    relieve.inputs['Distance'].default_value = 0.03
    nt.links.new(coord.outputs['Object'], mapa.inputs['Vector'])
    nt.links.new(mapa.outputs['Vector'], ladrillo.inputs['Vector'])
    nt.links.new(ladrillo.outputs['Color'], bsdf.inputs['Base Color'])
    nt.links.new(ladrillo.outputs['Fac'], relieve.inputs['Height'])
    nt.links.new(relieve.outputs['Normal'], bsdf.inputs['Normal'])
    _set(bsdf.inputs['Roughness'], 0.82)
    return m

def material_suelo(nombre='Adoquin', tipo='adoquin'):
    """Suelos con textura: adoquín / césped / asfalto / tierra / nieve.
    Un suelo de color plano = video pobre, prohibido."""
    if tipo == 'adoquin':
        return material_ladrillo(nombre, base=(0.66, 0.34, 0.22),
                                 mortero=(0.55, 0.42, 0.34), escala=7.0)
    tonos = {'cesped': (0.24, 0.52, 0.2), 'asfalto': (0.16, 0.16, 0.18),
             'tierra': (0.55, 0.42, 0.3), 'nieve': (0.92, 0.94, 1.0),
             'arena': (0.85, 0.72, 0.5)}
    return material_pbr(nombre, tonos.get(tipo, tonos['tierra']),
                        rugosidad=0.95, variacion=0.35, escala_ruido=14.0,
                        bump=0.5)

def material_cristal(nombre='Cristal', tinte=(0.65, 0.8, 0.95)):
    m = bpy.data.materials.get(nombre)
    if m:
        return m
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    bsdf = m.node_tree.nodes['Principled BSDF']
    _set(bsdf.inputs['Base Color'], (*tinte, 1))
    _set(bsdf.inputs['Roughness'], 0.08)
    _set(bsdf.inputs['Metallic'], 0.1)
    try:
        _set(bsdf.inputs['Transmission Weight'], 0.6)
    except Exception:
        pass
    return m

def material_emisivo(nombre, color, fuerza=3.0):
    return material_pbr(nombre, color, rugosidad=0.4, variacion=0.03,
                        emision=color, fuerza_emision=fuerza)

# ---------------------------------------------------------------- cielo/luz
def cielo_hora_dorada(hora='dorada'):
    """Degradado pastel + nubes procedurales suaves (el cielo del reel
    nunca es un color plano: hay nubes rosadas y neblina al horizonte)."""
    w = bpy.data.worlds.new('Cielo'); w.use_nodes = True
    nt = w.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputWorld')
    bg = nt.nodes.new('ShaderNodeBackground')
    bg.inputs[1].default_value = {'dia': 1.0, 'dorada': 0.9, 'noche': 0.35}[hora]
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    paletas = {
        'dia':    [(0.42, (0.95, 0.85, 0.7, 1)), (0.62, (0.45, 0.68, 1.0, 1))],
        'dorada': [(0.42, (1.0, 0.58, 0.38, 1)), (0.62, (0.5, 0.66, 0.98, 1))],
        'noche':  [(0.42, (0.35, 0.3, 0.5, 1)), (0.62, (0.08, 0.12, 0.3, 1))],
    }[hora]
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[0].color = paletas[0]
    ramp.color_ramp.elements[1].position, ramp.color_ramp.elements[1].color = paletas[1]
    medio = ramp.color_ramp.elements.new(0.52)
    medio.color = (1.0, 0.76, 0.72, 1) if hora != 'noche' else (0.25, 0.28, 0.48, 1)
    coord = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nubes = nt.nodes.new('ShaderNodeTexNoise')
    nubes.inputs['Scale'].default_value = 2.2
    nubes.inputs['Detail'].default_value = 5.0
    mezcla = nt.nodes.new('ShaderNodeMixRGB'); mezcla.blend_type = 'SCREEN'
    mezcla.inputs[0].default_value = 0.22
    mezcla.inputs[2].default_value = (1.0, 0.85, 0.8, 1)
    nt.links.new(coord.outputs['Generated'], sep.inputs[0])
    nt.links.new(coord.outputs['Generated'], nubes.inputs['Vector'])
    nt.links.new(sep.outputs['Z'], ramp.inputs[0])
    nt.links.new(ramp.outputs[0], mezcla.inputs[1])
    nt.links.new(mezcla.outputs['Color'], bg.inputs[0])
    nt.links.new(bg.outputs[0], out.inputs[0])
    return w

def niebla_pastel(densidad=0.012, color=(1.0, 0.8, 0.7)):
    """Volumen de niebla ligera: profundidad y neblina al horizonte,
    como en el reel. Densidad baja; si tapa el dato, bajarla."""
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 6), scale=(45, 45, 7))
    caja = bpy.context.object; caja.name = 'Niebla'
    m = bpy.data.materials.new('NieblaMat'); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    vol = nt.nodes.new('ShaderNodeVolumePrincipled')
    vol.inputs['Color'].default_value = (*color, 1)
    vol.inputs['Density'].default_value = densidad
    try:
        vol.inputs['Anisotropy'].default_value = 0.4
    except Exception:
        pass
    nt.links.new(vol.outputs[0], out.inputs['Volume'])
    caja.data.materials.append(m)
    caja.display_type = 'WIRE'
    return caja

def compositor_calidad():
    """Bloom en luces/farolas + viñeta suave. Sin esto, el render se
    ve plano comparado con la referencia."""
    s = bpy.context.scene
    s.use_nodes = True
    nt = s.node_tree
    if nt is None:
        return
    nt.nodes.clear()
    capa = nt.nodes.new('CompositorNodeRLayers')
    brillo = nt.nodes.new('CompositorNodeGlare')
    try:
        brillo.glare_type = 'FOG_GLOW'; brillo.quality = 'HIGH'
        brillo.threshold = 0.85; brillo.mix = -0.35; brillo.size = 7
    except Exception:
        pass
    curva = nt.nodes.new('CompositorNodeHueSat')
    curva.inputs['Saturation'].default_value = 1.08
    salida = nt.nodes.new('CompositorNodeComposite')
    nt.links.new(capa.outputs['Image'], brillo.inputs['Image'])
    nt.links.new(brillo.outputs['Image'], curva.inputs['Image'])
    nt.links.new(curva.outputs['Image'], salida.inputs['Image'])

# ---------------------------------------------------------------- escena
def escena(hora='dorada', motor='EEVEE', calidad='alta'):
    """hora: dia|dorada|noche. motor: EEVEE (rápido) | CYCLES (final).
    calidad alta = 1080x1920, samples altos, DOF, motion blur, bloom."""
    s = bpy.context.scene
    if motor == 'CYCLES':
        s.render.engine = 'CYCLES'
        s.cycles.samples = 192 if calidad == 'alta' else 64
        s.cycles.use_denoising = True
        try:
            s.cycles.device = 'GPU'
        except Exception:
            pass
        s.cycles.max_bounces = 8
    else:
        s.render.engine = 'BLENDER_EEVEE_NEXT' if hasattr(s, 'eevee') else 'BLENDER_EEVEE'
        ee = s.eevee
        for attr, val in (('taa_render_samples', 128 if calidad == 'alta' else 64),
                          ('use_shadow_jitter_viewport', True),
                          ('shadow_ray_count', 2), ('shadow_step_count', 8),
                          ('use_volumetric_shadows', True),
                          ('volumetric_tile_size', '4')):
            try:
                setattr(ee, attr, val)
            except Exception:
                pass
    s.render.resolution_x, s.render.resolution_y = 1080, 1920
    s.render.resolution_percentage = 100
    s.render.fps = 30
    s.render.use_motion_blur = True
    s.render.motion_blur_shutter = 0.5
    s.render.film_transparent = False
    # AgX con contraste: color rico sin quemar los brillos del atardecer
    try:
        s.view_settings.view_transform = 'AgX'
        s.view_settings.look = 'Medium High Contrast'
    except Exception:
        s.view_settings.view_transform = 'Standard'
    s.world = cielo_hora_dorada(hora)
    # Cámara de vuelo con profundidad de campo suave (primer plano
    # desenfocado al pasar cerca de props, como en la referencia)
    bpy.ops.object.camera_add(location=(0, -15, 4.5),
                              rotation=(math.radians(76), 0, 0))
    cam = bpy.context.object; cam.data.lens = 30; s.camera = cam
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = 15
    cam.data.dof.aperture_fstop = 2.8
    # Sol bajo, sombras largas y suaves
    elev = {'dia': 52, 'dorada': 17, 'noche': 5}[hora]
    bpy.ops.object.light_add(type='SUN', location=(9, -7, 9),
                             rotation=(math.radians(90 - elev), 0,
                                       math.radians(38)))
    sol = bpy.context.object
    sol.data.energy = {'dia': 4.5, 'dorada': 3.6, 'noche': 0.45}[hora]
    sol.data.color = (1.0, 0.8, 0.62) if hora != 'noche' else (0.62, 0.72, 1.0)
    sol.data.angle = math.radians(5)
    # Relleno de cielo + rebote cálido del suelo
    bpy.ops.object.light_add(type='AREA', location=(-7, -5, 11))
    relleno = bpy.context.object
    relleno.data.energy = 350; relleno.data.color = (0.68, 0.8, 1.0)
    relleno.data.size = 14
    bpy.ops.object.light_add(type='AREA', location=(5, 6, 1.5),
                             rotation=(math.radians(180), 0, 0))
    rebote = bpy.context.object
    rebote.data.energy = 90; rebote.data.color = (1.0, 0.75, 0.55)
    rebote.data.size = 16
    # Suelo base TEXTURIZADO (nunca plano); cada mundo lo reemplaza
    bpy.ops.mesh.primitive_plane_add(size=90, location=(0, 0, 0))
    suelo = bpy.context.object; suelo.name = 'SueloBase'
    suelo.data.materials.append(material_suelo('SueloBaseMat', 'adoquin'))
    niebla_pastel(0.010 if hora != 'noche' else 0.016)
    compositor_calidad()
    return cam

if __name__ == '__main__':
    limpiar(); escena()
    print('Escena alta densidad lista: 1080x1920, PBR procedural, '
          'niebla, bloom, DOF, motion blur.')
