
import bpy
import math
import os
import sys
import mathutils

# ==========================================
# ANIMAX STUDIO - CEREBRO HUMANO 3D
# Generador educativo independiente
# ==========================================

BASE = os.getcwd()
ASSETS = os.path.join(BASE, "assets")
VIDEOS = os.path.join(BASE, "videos")

os.makedirs(ASSETS, exist_ok=True)
os.makedirs(VIDEOS, exist_ok=True)

MODELO = os.path.join(ASSETS, "human-brain.glb")
SALIDA = os.path.join(VIDEOS, "ANIMAX_cerebro_preview.mp4")

if not os.path.exists(MODELO):
    raise FileNotFoundError(
        "No se encontro assets/human-brain.glb"
    )

# Limpiar escena sin modificar archivos externos
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

# Configuracion de render
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE_NEXT"
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 50
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 1440

scene.render.image_settings.file_format = "PNG"
scene.render.film_transparent = False
scene.view_settings.view_transform = "AgX"

# Fondo oscuro
scene.world.color = (0.008, 0.012, 0.025)

# Importar cerebro
bpy.ops.import_scene.gltf(filepath=MODELO)

objetos = [
    obj for obj in scene.objects
    if obj.type == "MESH"
]

if not objetos:
    raise RuntimeError("El modelo GLB no contiene mallas 3D.")

# Centrar y ajustar modelo
for obj in objetos:
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
    obj.select_set(False)

centro = sum(
    (obj.matrix_world.translation for obj in objetos),
    mathutils.Vector((0, 0, 0))
) / len(objetos)

for obj in objetos:
    obj.location -= centro

bpy.context.view_layer.update()

dimensiones = [
    max(obj.dimensions[i] for obj in objetos)
    for i in range(3)
]
escala = 3.0 / max(dimensiones)

for obj in objetos:
    obj.scale *= escala

bpy.context.view_layer.update()

# Camara
bpy.ops.object.camera_add(location=(0, -7, 2.2))
camera = bpy.context.object
camera.name = "Camara_Cerebro"
scene.camera = camera

objetivo = mathutils.Vector((0, 0, 0))
direccion = objetivo - camera.location
camera.rotation_euler = direccion.to_track_quat("-Z", "Y").to_euler()
camera.data.lens = 48

# Iluminacion
def crear_luz(nombre, ubicacion, potencia, color, tamano):
    bpy.ops.object.light_add(
        type="AREA",
        location=ubicacion
    )
    luz = bpy.context.object
    luz.name = nombre
    luz.data.energy = potencia
    luz.data.color = color
    luz.data.shape = "DISK"
    luz.data.size = tamano
    luz.rotation_euler = (
        mathutils.Vector((0, 0, 0)) - luz.location
    ).to_track_quat("-Z", "Y").to_euler()
    return luz

crear_luz(
    "Luz_Principal",
    (0, -4, 5),
    1100,
    (0.55, 0.75, 1.0),
    5
)

crear_luz(
    "Luz_Azul",
    (4, 1, 2),
    1400,
    (0.05, 0.35, 1.0),
    4
)

crear_luz(
    "Luz_Relleno",
    (-4, -1, 0),
    900,
    (1.0, 0.25, 0.18),
    3
)

# Animacion de camara
camera.location = (0, -7, 2.2)
camera.keyframe_insert(data_path="location", frame=1)

camera.location = (0.5, -6.2, 1.5)
camera.keyframe_insert(data_path="location", frame=360)

camera.location = (-0.5, -6.5, 2.5)
camera.keyframe_insert(data_path="location", frame=720)

camera.location = (0, -7, 2.2)
camera.keyframe_insert(data_path="location", frame=1440)

# Titulo 3D
def crear_texto(nombre, contenido, ubicacion, tamano):
    bpy.ops.object.text_add(location=ubicacion)
    texto = bpy.context.object
    texto.name = nombre
    texto.data.body = contenido
    texto.data.size = tamano
    texto.data.extrude = 0.003
    texto.data.align_x = "CENTER"
    texto.data.align_y = "CENTER"
    texto.rotation_euler = (
        math.radians(90),
        0,
        0
    )
    return texto

titulo = crear_texto(
    "Titulo",
    "ANIMAX STUDIO",
    (0, -2.0, 2.6),
    0.32
)

subtitulo = crear_texto(
    "Subtitulo",
    "CEREBRO HUMANO 3D",
    (0, -2.0, 2.2),
    0.20
)

# Animar aparicion de textos
for texto in (titulo, subtitulo):
    texto.hide_render = True
    texto.keyframe_insert(
        data_path="hide_render",
        frame=1
    )
    texto.hide_render = False
    texto.keyframe_insert(
        data_path="hide_render",
        frame=48
    )

# Exportar video
scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
scene.render.filepath = SALIDA

# Vista previa de 60 segundos
scene.render.resolution_percentage = 50
scene.frame_set(1)

print("ANIMAX STUDIO: preparando cerebro humano 3D...")
print("Duracion: 60 segundos")
print("Resolucion: 1920x1080 al 50%")
print("Salida:", SALIDA)

bpy.ops.render.render(animation=True)

print("VIDEO DEL CEREBRO GENERADO CORRECTAMENTE")
