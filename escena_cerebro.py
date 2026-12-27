
import bpy
import math
import os
import mathutils

# ==========================================
# ANIMAX STUDIO - CEREBRO HUMANO 3D
# Version 1.1
# ==========================================

BASE = os.getcwd()
ASSETS = os.path.join(BASE, "assets")
VIDEOS = os.path.join(BASE, "videos")

os.makedirs(ASSETS, exist_ok=True)
os.makedirs(VIDEOS, exist_ok=True)

MODELO = os.path.join(ASSETS, "human-brain.glb")
SALIDA = os.path.join(VIDEOS, "ANIMAX_cerebro_preview.mp4")

if not os.path.exists(MODELO):
    raise FileNotFoundError("No se encontro assets/human-brain.glb")

# LIMPIAR ESCENA
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

# CONFIGURACION
scene = bpy.context.scene

motores = {
    item.identifier
    for item in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items
}

if "BLENDER_EEVEE_NEXT" in motores:
    scene.render.engine = "BLENDER_EEVEE_NEXT"
elif "BLENDER_EEVEE" in motores:
    scene.render.engine = "BLENDER_EEVEE"
else:
    raise RuntimeError("No se encontro un motor EEVEE compatible.")

scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 50
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 1440

scene.render.film_transparent = False
scene.view_settings.view_transform = "AgX"
scene.world.color = (0.008, 0.012, 0.025)

# IMPORTAR MODELO
bpy.ops.import_scene.gltf(filepath=MODELO)

objetos = [
    obj for obj in scene.objects
    if obj.type == "MESH"
]

if not objetos:
    raise RuntimeError("El modelo GLB no contiene mallas 3D.")

# CENTRAR MODELO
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

# CAMARA
bpy.ops.object.camera_add(location=(0, -7, 2.2))
camera = bpy.context.object
camera.name = "Camara_Cerebro"
scene.camera = camera
camera.data.lens = 48

def mirar_al_centro(objeto):
    direccion = mathutils.Vector((0, 0, 0)) - objeto.location
    objeto.rotation_euler = direccion.to_track_quat("-Z", "Y").to_euler()

mirar_al_centro(camera)

# ILUMINACION
def crear_luz(nombre, ubicacion, potencia, color, tamano):
    bpy.ops.object.light_add(type="AREA", location=ubicacion)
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

crear_luz("Luz_Principal", (0, -4, 5), 1100, (0.55, 0.75, 1.0), 5)
crear_luz("Luz_Azul", (4, 1, 2), 1400, (0.05, 0.35, 1.0), 4)
crear_luz("Luz_Relleno", (-4, -1, 0), 900, (1.0, 0.25, 0.18), 3)

# ANIMACION DE CAMARA
posiciones = [
    (1, (0, -7, 2.2)),
    (360, (0.5, -6.2, 1.5)),
    (720, (-0.5, -6.5, 2.5)),
    (1080, (0.5, -6.4, 1.8)),
    (1440, (0, -7, 2.2))
]

for frame, posicion in posiciones:
    camera.location = posicion
    mirar_al_centro(camera)
    camera.keyframe_insert(data_path="location", frame=frame)
    camera.keyframe_insert(data_path="rotation_euler", frame=frame)

# TITULOS
def crear_texto(nombre, contenido, ubicacion, tamano):
    bpy.ops.object.text_add(location=ubicacion)
    texto = bpy.context.object
    texto.name = nombre
    texto.data.body = contenido
    texto.data.size = tamano
    texto.data.extrude = 0.003
    texto.data.align_x = "CENTER"
    texto.data.align_y = "CENTER"
    texto.rotation_euler = (math.radians(90), 0, 0)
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

for texto in (titulo, subtitulo):
    texto.hide_render = True
    texto.keyframe_insert(data_path="hide_render", frame=1)
    texto.hide_render = False
    texto.keyframe_insert(data_path="hide_render", frame=48)

# EXPORTAR VIDEO
scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
scene.render.filepath = SALIDA

scene.frame_set(1)

print("ANIMAX STUDIO - CEREBRO HUMANO 3D")
print("Duracion: 60 segundos")
print("Resolucion: 1920x1080 al 50%")
print("Iniciando render...")

bpy.ops.render.render(animation=True)

print("VIDEO DEL CEREBRO GENERADO:", SALIDA)
