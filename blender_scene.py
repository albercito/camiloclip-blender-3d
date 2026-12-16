"""Plantilla de escena CamiloClip: mundo-diorama low-poly hora dorada.
Vertical 1080x1920, Eevee, materiales mate, sol bajo, sombras largas,
cielo degradado rosa/naranja/azul, motion blur para whip pans.
Uso: blender --background --python scripts/blender_scene.py
"""
import bpy, math

def limpiar():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()

def material_mate(nombre, color, rugosidad=0.9):
    """Color plano saturado, mate, sin contorno ni toon."""
    m = bpy.data.materials.get(nombre)
    if m: return m
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    bsdf = m.node_tree.nodes['Principled BSDF']
    bsdf.inputs['Base Color'].default_value = (*color, 1)
    bsdf.inputs['Roughness'].default_value = rugosidad
    return m

def cielo_hora_dorada():
    """Degradado vertical: azul pastel arriba, rosa/naranja al horizonte."""
    w = bpy.data.worlds.new('Cielo'); w.use_nodes = True
    nt = w.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputWorld')
    bg = nt.nodes.new('ShaderNodeBackground'); bg.inputs[1].default_value = 0.85
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = 0.42
    ramp.color_ramp.elements[0].color = (1.0, 0.62, 0.42, 1)   # naranja horizonte
    ramp.color_ramp.elements[1].position = 0.62
    ramp.color_ramp.elements[1].color = (0.55, 0.72, 1.0, 1)   # azul pastel
    e = ramp.color_ramp.elements.new(0.52); e.color = (1.0, 0.78, 0.72, 1)  # rosa
    coord = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(coord.outputs['Generated'], sep.inputs[0])
    nt.links.new(sep.outputs['Z'], ramp.inputs[0])
    nt.links.new(ramp.outputs[0], bg.inputs[0])
    nt.links.new(bg.outputs[0], out.inputs[0])
    return w

def escena(hora='dorada'):
    """hora: 'dia' | 'dorada' | 'noche' (farolas/guirnaldas se encienden)."""
    s = bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE_NEXT' if hasattr(s, 'eevee') else 'BLENDER_EEVEE'
    s.render.resolution_x, s.render.resolution_y = 1080, 1920
    s.render.resolution_percentage = 100
    s.render.fps = 30
    s.render.use_motion_blur = True          # whip pans con barrido
    s.render.motion_blur_shutter = 0.5
    s.view_settings.view_transform = 'Standard'  # colores saturados
    s.world = cielo_hora_dorada()
    # Cámara de vuelo: empieza baja, mirando al mundo; se anima con curvas
    bpy.ops.object.camera_add(location=(0, -14, 4), rotation=(math.radians(78), 0, 0))
    cam = bpy.context.object; cam.data.lens = 28; s.camera = cam
    # Sol bajo de hora dorada: sombras largas suaves azuladas
    elev = {'dia': 55, 'dorada': 18, 'noche': 6}[hora]
    bpy.ops.object.light_add(type='SUN', location=(8, -6, 8),
                             rotation=(math.radians(90 - elev), 0, math.radians(35)))
    sol = bpy.context.object
    sol.data.energy = {'dia': 4.0, 'dorada': 3.2, 'noche': 0.5}[hora]
    sol.data.color = (1.0, 0.82, 0.66) if hora != 'noche' else (0.6, 0.7, 1.0)
    sol.data.angle = math.radians(4)         # sombras suaves
    # Relleno azul pastel del cielo
    bpy.ops.object.light_add(type='AREA', location=(-6, -4, 10))
    relleno = bpy.context.object; relleno.data.energy = 300
    relleno.data.color = (0.7, 0.8, 1.0); relleno.data.size = 12
    # Suelo base del diorama
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0))
    bpy.context.object.data.materials.append(material_mate('Suelo', (0.76, 0.72, 0.62)))

if __name__ == '__main__':
    limpiar(); escena()
    print('Escena diorama lista: 1080x1920, Eevee, hora dorada, motion blur.')
