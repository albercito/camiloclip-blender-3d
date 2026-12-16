"""Plantilla de escena CamiloClip: vertical 1080x1920, Eevee, toon + contorno.
Uso: blender --background --python scripts/blender_scene.py
"""
import bpy, math

def limpiar():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()

def material_toon(nombre, color):
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    toon = nt.nodes.new('ShaderNodeBsdfToon')
    toon.inputs['Color'].default_value = (*color, 1)
    toon.inputs['Size'].default_value = 0.55
    toon.inputs['Smooth'].default_value = 0.08
    nt.links.new(toon.outputs[0], out.inputs[0])
    return m

def contorno(obj, grosor=0.012):
    """Inverted hull: copia con Solidify invertido en negro."""
    mod = obj.modifiers.new('Contorno', 'SOLIDIFY')
    mod.thickness = grosor; mod.offset = 1.0
    mod.use_flip_normals = True; mod.material_offset = 1
    negro = bpy.data.materials.get('ContornoNegro') or material_toon('ContornoNegro', (0.02,0.02,0.02))
    if len(obj.data.materials) < 2:
        obj.data.materials.append(negro)

def escena():
    s = bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE_NEXT' if hasattr(s, 'eevee') else 'BLENDER_EEVEE'
    s.render.resolution_x, s.render.resolution_y = 1080, 1920
    s.render.resolution_percentage = 100
    s.render.fps = 30
    s.view_settings.view_transform = 'Standard'  # colores planos saturados
    s.world = bpy.data.worlds.new('Mundo'); s.world.use_nodes = True
    s.world.node_tree.nodes['Background'].inputs[0].default_value = (0.55,0.75,1,1)
    s.world.node_tree.nodes['Background'].inputs[1].default_value = 0.6
    # Cámara vertical
    bpy.ops.object.camera_add(location=(0,-7,1.6), rotation=(math.radians(90),0,0))
    cam = bpy.context.object; cam.data.lens = 32; s.camera = cam
    # Luz principal suave + relleno azulado
    bpy.ops.object.light_add(type='SUN', location=(3,-4,6), rotation=(math.radians(50),0,math.radians(30)))
    bpy.context.object.data.energy = 3.0
    bpy.ops.object.light_add(type='AREA', location=(-3,-3,3))
    relleno = bpy.context.object; relleno.data.energy = 250
    relleno.data.color = (0.7,0.8,1.0)
    # Suelo base
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0,0,0))
    bpy.context.object.data.materials.append(material_toon('Suelo',(0.85,0.8,0.7)))

if __name__ == '__main__':
    limpiar(); escena()
    print('Escena CamiloClip lista: 1080x1920, Eevee, toon.')
