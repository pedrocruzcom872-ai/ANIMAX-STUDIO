
import bpy
import math
import os

# =====================================
# ANIMAX STUDIO - CORAZON 3D
# =====================================

os.makedirs("videos", exist_ok=True)

# Limpiar escena
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
scene.eevee.taa_render_samples = 64

# Resolucion y calidad
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.fps = 24

# Fondo oscuro cinematografico
world = bpy.data.worlds.new("Fondo_ANIMAX")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (
    0.003, 0.006, 0.02, 1
)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.3

# Color
scene.view_settings.view_transform = 'AgX'

# =====================================
# MATERIALES
# =====================================

def crear_material(nombre, color, metalico=0.0, rugosidad=0.35):
    material = bpy.data.materials.new(nombre)
    material.diffuse_color = (*color, 1)
    material.use_nodes = True

    principled = material.node_tree.nodes.get("Principled BSDF")
    principled.inputs["Base Color"].default_value = (*color, 1)
    principled.inputs["Metallic"].default_value = metalico
    principled.inputs["Roughness"].default_value = rugosidad

    return material

rojo = crear_material(
    "Rojo organico",
    (0.55, 0.008, 0.025),
    0.05,
    0.28
)

rojo_claro = crear_material(
    "Arterias rojas",
    (0.8, 0.025, 0.035),
    0.0,
    0.3
)

azul = crear_material(
    "Venas azules",
    (0.015, 0.12, 0.55),
    0.05,
    0.3
)

# =====================================
# CUERPO DEL CORAZON
# =====================================

curva = bpy.data.curves.new(
    "Forma del corazon",
    type='CURVE'
)
curva.dimensions = '2D'
curva.fill_mode = 'BOTH'
curva.extrude = 0.22
curva.bevel_depth = 0.065
curva.bevel_resolution = 5
curva.resolution_u = 24

spline = curva.splines.new('POLY')
cantidad = 160
spline.points.add(cantidad - 1)

for i in range(cantidad):
    t = 2 * math.pi * i / cantidad

    x = 16 * math.sin(t) ** 3
    y = (
        13 * math.cos(t)
        - 5 * math.cos(2 * t)
        - 2 * math.cos(3 * t)
        - math.cos(4 * t)
    )

    spline.points[i].co = (
        x * 0.075,
        y * 0.075,
        0,
        1
    )

spline.use_cyclic_u = True

corazon = bpy.data.objects.new(
    "Corazon_ANIMAX_3D",
    curva
)
bpy.context.collection.objects.link(corazon)

corazon.rotation_euler[0] = math.radians(90)
corazon.data.materials.append(rojo)

# =====================================
# VASOS SANGUINEOS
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

# Arco arterial
crear_vaso(
    "Arteria principal",
    [
        (-0.22, -0.34, 0.88),
        (-0.25, -0.34, 1.25),
        (0.0, -0.34, 1.42),
        (0.28, -0.34, 1.32),
        (0.32, -0.34, 0.98)
    ],
    rojo_claro,
    0.105
)

# Ramificaciones arteriales
crear_vaso(
    "Rama arterial izquierda",
    [
        (-0.15, -0.34, 1.22),
        (-0.42, -0.34, 1.52),
        (-0.58, -0.34, 1.62)
    ],
    rojo_claro,
    0.065
)

crear_vaso(
    "Rama arterial derecha",
    [
        (0.12, -0.34, 1.28),
        (0.42, -0.34, 1.52),
        (0.55, -0.34, 1.58)
    ],
    rojo_claro,
    0.065
)

# Vena azul
crear_vaso(
    "Vena principal",
    [
        (0.55, -0.32, 1.55),
        (0.62, -0.32, 1.25),
        (0.48, -0.32, 0.95)
    ],
    azul,
    0.085
)

# =====================================
# CAMARA
# =====================================

bpy.ops.object.camera_add(location=(0, -7, 0.15))
camera = bpy.context.object
camera.name = "Camara_ANIMAX"
camera.data.lens = 52
camera.rotation_euler = (
    math.radians(90),
    0,
    0
)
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

    direccion = -luz.location
    luz.rotation_euler = direccion.to_track_quat(
        '-Z', 'Y'
    ).to_euler()

crear_luz(
    "Luz principal",
    (-3, -4, 4),
    650,
    (1.0, 0.65, 0.65),
    4
)

crear_luz(
    "Luz azul",
    (3, -2, 1),
    500,
    (0.08, 0.25, 1.0),
    3
)

crear_luz(
    "Luz de contorno",
    (0, 2, 3),
    900,
    (1.0, 0.03, 0.04),
    3
)

# =====================================
# RENDER
# =====================================

scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = os.path.abspath(
    "videos/animax_prueba.png"
)

scene.camera.data.lens = 52

bpy.ops.render.render(write_still=True)

if not os.path.exists(scene.render.filepath):
    raise FileNotFoundError(
        "ANIMAX: No se encontro la imagen"
    )

print("ANIMAX STUDIO: CORAZON 3D COMPLETADO")
print("Imagen:", scene.render.filepath)
print("Tamano:", os.path.getsize(scene.render.filepath))
