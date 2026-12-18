
import bpy
import math
import mathutils
import os

# ==========================================
# ANIMAX STUDIO - CORAZON ANATOMICO 3D
# ==========================================

os.makedirs("videos", exist_ok=True)

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
scene.eevee.taa_render_samples = 128
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.view_settings.view_transform = 'AgX'

# ==========================================
# FONDO
# ==========================================

world = bpy.data.worlds.new("ANIMAX_Fondo")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (
    0.002, 0.004, 0.012, 1
)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.3

# ==========================================
# MATERIALES ORGANICOS
# ==========================================

def material_organico(nombre, color, rugosidad=0.38):
    mat = bpy.data.materials.new(nombre)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True

    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    shader = nodes.get("Principled BSDF")

    shader.inputs["Base Color"].default_value = (*color, 1)
    shader.inputs["Roughness"].default_value = rugosidad

    if "Subsurface Weight" in shader.inputs:
        shader.inputs["Subsurface Weight"].default_value = 0.12

    ruido = nodes.new("ShaderNodeTexNoise")
    ruido.inputs["Scale"].default_value = 32
    ruido.inputs["Detail"].default_value = 4
    ruido.inputs["Roughness"].default_value = 0.7

    relieve = nodes.new("ShaderNodeBump")
    relieve.inputs["Strength"].default_value = 0.22
    relieve.inputs["Distance"].default_value = 0.045

    links.new(ruido.outputs["Fac"], relieve.inputs["Height"])
    links.new(relieve.outputs["Normal"], shader.inputs["Normal"])

    return mat

tejido = material_organico(
    "Tejido cardiaco realista",
    (0.30, 0.025, 0.045)
)

tejido_claro = material_organico(
    "Tejido muscular iluminado",
    (0.46, 0.045, 0.065)
)

arteria = material_organico(
    "Arterias rojas",
    (0.65, 0.035, 0.045)
)

vena = material_organico(
    "Venas azuladas",
    (0.025, 0.12, 0.38)
)

coronaria = material_organico(
    "Vasos coronarios",
    (0.48, 0.025, 0.035)
)

# ==========================================
# CUERPO DEL CORAZON
# ==========================================

meta = bpy.data.metaballs.new("Masa_Cardiaca")
meta.resolution = 0.045
meta.render_resolution = 0.025
meta.threshold = 0.62

corazon = bpy.data.objects.new("Corazon_ANIMAX", meta)
bpy.context.collection.objects.link(corazon)

def masa(x, y, z, sx, sy, sz):
    elemento = meta.elements.new()
    elemento.type = 'ELLIPSOID'
    elemento.co = (x, y, z)
    elemento.size_x = sx
    elemento.size_y = sy
    elemento.size_z = sz

# Ventrículo izquierdo
masa(-0.38, 0, -0.25, 0.68, 0.43, 0.90)

# Ventrículo derecho
masa(0.32, -0.06, -0.18, 0.58, 0.43, 0.78)

# Zona superior
masa(-0.42, 0, 0.48, 0.48, 0.38, 0.52)
masa(0.32, 0, 0.48, 0.48, 0.38, 0.49)

# Aurículas
masa(-0.48, -0.02, 0.88, 0.37, 0.32, 0.35)
masa(0.30, -0.02, 0.87, 0.35, 0.32, 0.34)

# Punta cardiaca
masa(-0.10, 0, -0.85, 0.30, 0.30, 0.43)

meta.materials.append(tejido)

bpy.context.view_layer.objects.active = corazon
corazon.select_set(True)
bpy.ops.object.convert(target='MESH')

corazon = bpy.context.object
corazon.name = "Corazon_Anatomico_ANIMAX"

for cara in corazon.data.polygons:
    cara.use_smooth = True

# Suavizado adicional
sub = corazon.modifiers.new("Suavizado_Organico", 'SUBSURF')
sub.levels = 1
sub.render_levels = 1

# ==========================================
# CREAR VASOS CURVOS
# ==========================================

def vaso(nombre, puntos, material, grosor):
    curva = bpy.data.curves.new(nombre, 'CURVE')
    curva.dimensions = '3D'
    curva.resolution_u = 24
    curva.bevel_depth = grosor
    curva.bevel_resolution = 5

    spline = curva.splines.new('BEZIER')
    spline.bezier_points.add(len(puntos) - 1)

    for p, coordenada in zip(spline.bezier_points, puntos):
        p.co = coordenada
        p.handle_left_type = 'AUTO'
        p.handle_right_type = 'AUTO'

    objeto = bpy.data.objects.new(nombre, curva)
    bpy.context.collection.objects.link(objeto)
    objeto.data.materials.append(material)
    return objeto

# ==========================================
# AORTA
# ==========================================

vaso("Aorta_Ascendente", [
    (-0.25, -0.25, 0.55),
    (-0.30, -0.25, 1.00),
    (-0.20, -0.25, 1.42)
], arteria, 0.15)

vaso("Arco_Aortico", [
    (-0.20, -0.25, 1.42),
    (0.05, -0.25, 1.68),
    (0.42, -0.25, 1.62),
    (0.58, -0.25, 1.32)
], arteria, 0.15)

# Ramas del arco
vaso("Rama_Aortica_1", [
    (-0.10, -0.25, 1.52),
    (-0.16, -0.25, 1.83),
    (-0.18, -0.25, 2.00)
], arteria, 0.065)

vaso("Rama_Aortica_2", [
    (0.10, -0.25, 1.64),
    (0.13, -0.25, 1.91)
], arteria, 0.065)

vaso("Rama_Aortica_3", [
    (0.34, -0.25, 1.61),
    (0.43, -0.25, 1.87)
], arteria, 0.065)

# ==========================================
# ARTERIA PULMONAR
# ==========================================

vaso("Tronco_Pulmonar", [
    (0.20, -0.40, 0.70),
    (0.42, -0.40, 1.02),
    (0.65, -0.40, 1.25)
], vena, 0.13)

vaso("Rama_Pulmonar_Derecha", [
    (0.65, -0.40, 1.25),
    (0.94, -0.40, 1.30),
    (1.15, -0.40, 1.20)
], vena, 0.095)

vaso("Rama_Pulmonar_Izquierda", [
    (0.65, -0.40, 1.25),
    (0.35, -0.40, 1.38),
    (0.10, -0.40, 1.30)
], vena, 0.095)

# ==========================================
# VENAS CAVAS
# ==========================================

vaso("Vena_Cava_Superior", [
    (0.70, -0.20, 1.30),
    (0.80, -0.20, 0.95),
    (0.72, -0.20, 0.55)
], vena, 0.12)

vaso("Vena_Cava_Inferior", [
    (0.75, -0.20, -0.65),
    (0.82, -0.20, -0.20),
    (0.72, -0.20, 0.30)
], vena, 0.11)

# ==========================================
# VASOS CORONARIOS SUPERFICIALES
# ==========================================

vaso("Coronaria_Principal", [
    (-0.65, -0.43, 0.55),
    (-0.48, -0.49, 0.25),
    (-0.20, -0.49, 0.05),
    (0.08, -0.45, -0.20),
    (0.18, -0.35, -0.55)
], coronaria, 0.035)

vaso("Rama_Coronaria_1", [
    (-0.20, -0.49, 0.05),
    (-0.38, -0.50, -0.25),
    (-0.48, -0.42, -0.55)
], coronaria, 0.025)

vaso("Rama_Coronaria_2", [
    (0.08, -0.45, -0.20),
    (0.30, -0.43, -0.40),
    (0.40, -0.35, -0.62)
], coronaria, 0.025)

vaso("Rama_Coronaria_3", [
    (-0.48, -0.49, 0.25),
    (-0.65, -0.42, 0.05),
    (-0.68, -0.35, -0.20)
], coronaria, 0.023)

# ==========================================
# CAMARA
# ==========================================

bpy.ops.object.camera_add(location=(0, -8.5, 0.35))
camera = bpy.context.object
camera.name = "Camara_ANIMAX"
camera.data.lens = 52

objetivo = mathutils.Vector((0, 0, 0.45))
direccion = objetivo - camera.location
camera.rotation_euler = direccion.to_track_quat(
    '-Z', 'Y'
).to_euler()

scene.camera = camera

# ==========================================
# ILUMINACION CINEMATOGRAFICA
# ==========================================

def luz_area(nombre, ubicacion, energia, color, tamano):
    bpy.ops.object.light_add(type='AREA', location=ubicacion)
    luz = bpy.context.object
    luz.name = nombre
    luz.data.energy = energia
    luz.data.color = color
    luz.data.shape = 'DISK'
    luz.data.size = tamano

    direccion = mathutils.Vector((0, 0, 0.4)) - luz.location
    luz.rotation_euler = direccion.to_track_quat(
        '-Z', 'Y'
    ).to_euler()

luz_area(
    "Luz_Principal",
    (-3, -4, 4),
    850,
    (1.0, 0.65, 0.60),
    4
)

luz_area(
    "Luz_Frontal",
    (2, -4, 1),
    500,
    (0.35, 0.48, 1.0),
    3
)

luz_area(
    "Luz_Trasera",
    (0, 2, 3),
    1100,
    (1.0, 0.08, 0.12),
    3
)

# ==========================================
# CONFIGURACION FINAL
# ==========================================

scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = os.path.abspath(
    "videos/animax_prueba.png"
)

scene.camera.data.lens = 52

bpy.ops.render.render(write_still=True)

if not os.path.exists(scene.render.filepath):
    raise FileNotFoundError("No se genero el render de ANIMAX")

print("ANIMAX STUDIO: CORAZON ANATOMICO RENDERIZADO")
print("Imagen:", scene.render.filepath)
print("Tamano:", os.path.getsize(scene.render.filepath))
