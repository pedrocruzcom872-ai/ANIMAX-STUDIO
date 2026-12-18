
import bpy
import math
import mathutils
import os

# =====================================
# ANIMAX STUDIO - CORAZON ORGANICO 3D
# =====================================

os.makedirs("videos", exist_ok=True)

# LIMPIAR ESCENA
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
scene.eevee.taa_render_samples = 64

scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.fps = 24
scene.view_settings.view_transform = 'AgX'

# =====================================
# FONDO
# =====================================

world = bpy.data.worlds.new("Fondo_ANIMAX")
scene.world = world
world.use_nodes = True

background = world.node_tree.nodes["Background"]
background.inputs["Color"].default_value = (
    0.002, 0.004, 0.015, 1
)
background.inputs["Strength"].default_value = 0.25

# =====================================
# MATERIALES
# =====================================

def crear_material(nombre, color, rugosidad=0.32, metalico=0.0):
    mat = bpy.data.materials.new(nombre)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True

    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*color, 1)
    shader.inputs["Roughness"].default_value = rugosidad
    shader.inputs["Metallic"].default_value = metalico

    return mat

rojo = crear_material(
    "Tejido cardiaco rojo",
    (0.38, 0.012, 0.035),
    0.3
)

rojo_claro = crear_material(
    "Arterias",
    (0.75, 0.025, 0.04),
    0.25
)

azul = crear_material(
    "Venas",
    (0.015, 0.10, 0.55),
    0.25
)

# =====================================
# CUERPO ORGANICO DEL CORAZON
# =====================================

meta = bpy.data.metaballs.new("Superficie_Cardiaca")
meta.resolution = 0.07
meta.render_resolution = 0.035
meta.threshold = 0.62

corazon = bpy.data.objects.new(
    "Corazon_Organico_ANIMAX",
    meta
)
bpy.context.collection.objects.link(corazon)

def agregar_masa(x, y, z, sx, sy, sz):
    elemento = meta.elements.new()
    elemento.type = 'ELLIPSOID'
    elemento.co = (x, y, z)
    elemento.size_x = sx
    elemento.size_y = sy
    elemento.size_z = sz

# Ventrículos
agregar_masa(-0.38, 0, -0.12, 0.78, 0.48, 0.88)
agregar_masa(0.35, 0, -0.08, 0.70, 0.45, 0.82)

# Parte superior del corazón
agregar_masa(-0.38, 0, 0.58, 0.53, 0.40, 0.52)
agregar_masa(0.34, 0, 0.60, 0.50, 0.40, 0.49)

# Punta inferior
agregar_masa(-0.03, 0, -0.72, 0.43, 0.39, 0.64)

meta.materials.append(rojo)

# Convertir superficie a malla
bpy.context.view_layer.objects.active = corazon
corazon.select_set(True)
bpy.ops.object.convert(target='MESH')

corazon = bpy.context.object
corazon.name = "Corazon_Organico_ANIMAX"

for cara in corazon.data.polygons:
    cara.use_smooth = True

# =====================================
# TUBOS Y VASOS SANGUINEOS
# =====================================

def crear_vaso(nombre, puntos, material, grosor):
    datos = bpy.data.curves.new(nombre, 'CURVE')
    datos.dimensions = '3D'
    datos.resolution_u = 24
    datos.bevel_depth = grosor
    datos.bevel_resolution = 5

    spline = datos.splines.new('BEZIER')
    spline.bezier_points.add(len(puntos) - 1)

    for punto, coordenada in zip(
        spline.bezier_points, puntos
    ):
        punto.co = coordenada
        punto.handle_left_type = 'AUTO'
        punto.handle_right_type = 'AUTO'

    objeto = bpy.data.objects.new(nombre, datos)
    bpy.context.collection.objects.link(objeto)
    objeto.data.materials.append(material)

    return objeto

# AORTA
crear_vaso(
    "Aorta",
    [
        (-0.22, -0.30, 0.65),
        (-0.28, -0.30, 1.15),
        (-0.10, -0.30, 1.48),
        (0.25, -0.30, 1.50),
        (0.45, -0.30, 1.25)
    ],
    rojo_claro,
    0.14
)

# RAMAS DE LA AORTA
crear_vaso(
    "Rama_Aortica_1",
    [
        (-0.16, -0.30, 1.32),
        (-0.28, -0.30, 1.65),
        (-0.30, -0.30, 1.85)
    ],
    rojo_claro,
    0.075
)

crear_vaso(
    "Rama_Aortica_2",
    [
        (0.03, -0.30, 1.45),
        (0.04, -0.30, 1.75),
        (0.08, -0.30, 1.91)
    ],
    rojo_claro,
    0.075
)

crear_vaso(
    "Rama_Aortica_3",
    [
        (0.23, -0.30, 1.42),
        (0.35, -0.30, 1.70),
        (0.40, -0.30, 1.82)
    ],
    rojo_claro,
    0.075
)

# ARTERIA PULMONAR
crear_vaso(
    "Arteria_Pulmonar",
    [
        (0.18, -0.48, 0.78),
        (0.38, -0.48, 1.12),
        (0.65, -0.48, 1.30),
        (0.88, -0.48, 1.22)
    ],
    azul,
    0.12
)

# VENAS PRINCIPALES
crear_vaso(
    "Vena_Cava_Superior",
    [
        (0.62, -0.36, 1.25),
        (0.80, -0.36, 0.92),
        (0.72, -0.36, 0.60)
    ],
    azul,
    0.11
)

crear_vaso(
    "Vena_Cava_Inferior",
    [
        (0.72, -0.36, -0.48),
        (0.82, -0.36, -0.12),
        (0.72, -0.36, 0.35)
    ],
    azul,
    0.10
)

# =====================================
# CAMARA
# =====================================

bpy.ops.object.camera_add(location=(0, -8, 0.25))

camera = bpy.context.object
camera.name = "Camara_ANIMAX"
camera.data.lens = 48

objetivo = mathutils.Vector((0, 0, 0.15))
direccion = objetivo - camera.location
camera.rotation_euler = direccion.to_track_quat(
    '-Z', 'Y'
).to_euler()

scene.camera = camera

# =====================================
# ILUMINACION
# =====================================

def crear_luz(nombre, ubicacion, energia, color, tamano):
    bpy.ops.object.light_add(
        type='AREA',
        location=ubicacion
    )

    luz = bpy.context.object
    luz.name = nombre
    luz.data.energy = energia
    luz.data.color = color
    luz.data.shape = 'DISK'
    luz.data.size = tamano

    direccion = mathutils.Vector((0, 0, 0)) - luz.location
    luz.rotation_euler = direccion.to_track_quat(
        '-Z', 'Y'
    ).to_euler()

crear_luz(
    "Luz_Principal",
    (-3, -4, 4),
    700,
    (1.0, 0.65, 0.60),
    4
)

crear_luz(
    "Luz_Azul",
    (3, -3, 1),
    550,
    (0.08, 0.25, 1.0),
    3
)

crear_luz(
    "Luz_Trasera",
    (0, 2, 3),
    900,
    (1.0, 0.04, 0.08),
    3
)

# =====================================
# RENDER FINAL
# =====================================

scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = os.path.abspath(
    "videos/animax_prueba.png"
)

bpy.ops.render.render(write_still=True)

if not os.path.exists(scene.render.filepath):
    raise FileNotFoundError(
        "ANIMAX: No se encontro la imagen renderizada"
    )

print("ANIMAX STUDIO: CORAZON ORGANICO COMPLETADO")
print("Imagen:", scene.render.filepath)
print("Tamano:", os.path.getsize(scene.render.filepath))
