
import bpy
import math
import mathutils
import os
import sys
import urllib.request

# ==================================================
# ANIMAX STUDIO - CORAZON CINEMATICO 3D
# Version completa
# ==================================================

os.makedirs("videos", exist_ok=True)
os.makedirs("assets", exist_ok=True)

ARGUMENTOS = sys.argv[
    sys.argv.index("--") + 1:
] if "--" in sys.argv else []

MODO_PRUEBA = "--prueba" in ARGUMENTOS
MODO_PREVIEW = "--vista-previa" in ARGUMENTOS

# ==================================================
# MODELO 3D
# ==================================================

modelo_url = (
    "https://github.com/pedrocruzcom872-ai/"
    "ANIMAX-STUDIO/releases/download/v1.0/human-heart.glb"
)

modelo_path = os.path.abspath("assets/human-heart.glb")

if not os.path.exists(modelo_path):
    print("ANIMAX: Descargando modelo anatomico...")

    solicitud = urllib.request.Request(
        modelo_url,
        headers={"User-Agent": "ANIMAX-STUDIO"}
    )

    with urllib.request.urlopen(
        solicitud, timeout=180
    ) as respuesta:
        with open(modelo_path, "wb") as archivo:
            archivo.write(respuesta.read())

if os.path.getsize(modelo_path) < 1000000:
    raise RuntimeError("Modelo 3D incompleto.")

# ==================================================
# LIMPIAR ESCENA
# ==================================================

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

scene = bpy.context.scene

try:
    scene.render.engine = 'BLENDER_EEVEE_NEXT'
except Exception:
    scene.render.engine = 'BLENDER_EEVEE'

scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100

if hasattr(scene, "eevee"):
    if hasattr(scene.eevee, "taa_render_samples"):
        scene.eevee.taa_render_samples = 64

scene.view_settings.view_transform = 'AgX'

scene.frame_start = 1
scene.frame_end = 240
scene.render.fps = 24

# ==================================================
# CALIDAD SEGUN EL MODO
# ==================================================

if MODO_PRUEBA:
    scene.render.resolution_percentage = 25

elif MODO_PREVIEW:
    scene.render.resolution_percentage = 50

else:
    scene.render.resolution_percentage = 100

# ==================================================
# FONDO
# ==================================================

world = bpy.data.worlds.new("ANIMAX_Fondo")
scene.world = world
world.use_nodes = True

world.node_tree.nodes["Background"].inputs[
    "Color"
].default_value = (0.002, 0.004, 0.012, 1)

world.node_tree.nodes["Background"].inputs[
    "Strength"
].default_value = 0.25

# ==================================================
# IMPORTAR MODELO
# ==================================================

antes = set(scene.objects)

bpy.ops.import_scene.gltf(filepath=modelo_path)

importados = [
    obj for obj in scene.objects
    if obj not in antes
]

mallas = [
    obj for obj in importados
    if obj.type == 'MESH'
]

if not mallas:
    raise RuntimeError("No se encontraron mallas.")

# ==================================================
# CENTRAR MODELO
# ==================================================

puntos = []

for obj in mallas:
    for esquina in obj.bound_box:
        puntos.append(
            obj.matrix_world @ mathutils.Vector(esquina)
        )

minimo = mathutils.Vector((
    min(p.x for p in puntos),
    min(p.y for p in puntos),
    min(p.z for p in puntos)
))

maximo = mathutils.Vector((
    max(p.x for p in puntos),
    max(p.y for p in puntos),
    max(p.z for p in puntos)
))

centro = (minimo + maximo) / 2
tamano = max(maximo - minimo)

if tamano <= 0:
    raise RuntimeError("Dimensiones invalidas.")

escala = 3.0 / tamano

transformacion = (
    mathutils.Matrix.Scale(escala, 4)
    @ mathutils.Matrix.Translation(-centro)
)

raices = [
    obj for obj in importados
    if obj.parent not in importados
]

for obj in raices:
    obj.matrix_world = (
        transformacion @ obj.matrix_world
    )

bpy.context.view_layer.update()

# ==================================================
# MEDIR CORAZON
# ==================================================

puntos = []

for obj in mallas:
    for esquina in obj.bound_box:
        puntos.append(
            obj.matrix_world @ mathutils.Vector(esquina)
        )

min_z = min(p.z for p in puntos)
max_z = max(p.z for p in puntos)
altura_total = max_z - min_z

# ==================================================
# CAMARA CINEMATOGRAFICA
# ==================================================

bpy.ops.object.camera_add(
    location=(0, -9, 1)
)

camera = bpy.context.object
camera.name = "Camara_ANIMAX"
camera.data.type = 'ORTHO'
camera.data.ortho_scale = 5.5

scene.camera = camera

objetivo = mathutils.Vector((0, 0, 0))

# Orbita gradual con margen para la punta.

for frame, angulo, zoom in [
    (1, -12, 6.0),
    (49, -12, 6.0),
    (96, -8, 5.8),
    (144, 0, 5.5),
    (192, 10, 5.5),
    (216, 15, 5.7),
    (240, 15, 5.7)
]:
    rad = math.radians(angulo)

    camera.location = (
        9 * math.sin(rad),
        -9 * math.cos(rad),
        1
    )

    direccion = objetivo - camera.location

    camera.rotation_euler = direccion.to_track_quat(
        '-Z', 'Y'
    ).to_euler()

    camera.data.ortho_scale = zoom

    camera.keyframe_insert(
        data_path="location", frame=frame
    )

    camera.keyframe_insert(
        data_path="rotation_euler", frame=frame
    )

    camera.data.keyframe_insert(
        data_path="ortho_scale", frame=frame
    )


# ==================================================
# ILUMINACION
# ==================================================

def luz_area(nombre, ubicacion, energia, color, tamano):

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

    direccion = (
        mathutils.Vector((0, 0, 0)) - luz.location
    )

    luz.rotation_euler = direccion.to_track_quat(
        '-Z', 'Y'
    ).to_euler()

    return luz


luz_area(
    "Luz_Principal",
    (-3, -4, 4),
    1200,
    (1.0, 0.65, 0.60),
    4
)

luz_area(
    "Luz_Frontal_Azul",
    (2, -4, 1),
    700,
    (0.35, 0.48, 1.0),
    3
)

luz_area(
    "Luz_Contorno_Roja",
    (0, 2, 3),
    1600,
    (1.0, 0.08, 0.12),
    3
)

luz_area(
    "Luz_Contorno_Azul",
    (-3, 2, -1),
    450,
    (0.10, 0.30, 1.0),
    3
)

# ==================================================
# LATIDO DEL CORAZON
# ==================================================

ciclo = [
    (0, 0.0),
    (3, 1.0),
    (6, 0.15),
    (9, 0.55),
    (13, 0.0)
]

for obj in mallas:

    if obj.data.users > 1:
        obj.data = obj.data.copy()

    if obj.data.shape_keys:
        print(
            "ANIMAX: Malla con formas existentes:",
            obj.name
        )
        continue

    obj.shape_key_add(name="Base_ANIMAX")

    contraccion = obj.shape_key_add(
        name="Contraccion_ANIMAX"
    )

    matriz = obj.matrix_world.copy()
    inversa = matriz.inverted()

    for vertice in contraccion.data:

        posicion = matriz @ vertice.co

        if altura_total > 0:
            altura = (
                posicion.z - min_z
            ) / altura_total
        else:
            altura = 0

        peso = max(0, min(1, 1 - altura))
        peso = peso ** 2

        posicion.x *= 1 - 0.06 * peso
        posicion.y *= 1 - 0.06 * peso
        posicion.z += altura_total * 0.025 * peso

        vertice.co = inversa @ posicion

    for inicio in range(1, 241, 24):

        for desplazamiento, intensidad in ciclo:

            frame = inicio + desplazamiento

            if frame <= 240:
                contraccion.value = intensidad

                contraccion.keyframe_insert(
                    data_path="value",
                    frame=frame
                )

# ==================================================
# MATERIAL DEL TITULO
# ==================================================

material_texto = bpy.data.materials.new(
    "ANIMAX_Texto_Cian"
)

material_texto.diffuse_color = (
    0.15, 0.75, 1.0, 1
)

material_texto.use_nodes = True

nodos = material_texto.node_tree.nodes
principled = nodos.get("Principled BSDF")

principled.inputs["Base Color"].default_value = (
    0.15, 0.75, 1.0, 1
)

principled.inputs["Emission Color"].default_value = (
    0.02, 0.35, 1.0, 1
)

principled.inputs["Emission Strength"].default_value = 1.5

# ==================================================
# TITULOS
# ==================================================

def crear_titulo(nombre, texto, tamano, altura):

    bpy.ops.object.text_add()

    obj = bpy.context.object
    obj.name = nombre
    obj.data.body = texto
    obj.data.align_x = 'CENTER'
    obj.data.align_y = 'CENTER'
    obj.data.size = tamano

    obj.data.extrude = 0.002
    obj.data.bevel_depth = 0.001

    obj.data.materials.append(material_texto)

    obj.parent = camera
    obj.location = (0, altura, -5)
    obj.rotation_euler = (0, 0, 0)

    return obj


titulo = crear_titulo(
    "Titulo_ANIMAX",
    "ANIMAX STUDIO",
    0.5,
    0.15
)

subtitulo = crear_titulo(
    "Subtitulo_ANIMAX",
    "CORAZÓN 3D",
    0.22,
    -0.4
)

# ==================================================
# VISIBILIDAD DE TITULOS
# ==================================================

for obj in [titulo, subtitulo]:

    for frame, oculto in [
        (1, False),
        (48, False),
        (49, True),
        (216, True),
        (217, False),
        (240, False)
    ]:

        obj.hide_render = oculto

        obj.keyframe_insert(
            data_path="hide_render",
            frame=frame
        )

# ==================================================
# VISIBILIDAD DEL CORAZON
# ==================================================

for obj in mallas:

    for frame, oculto in [
        (1, True),
        (48, True),
        (49, False),
        (216, False),
        (217, True),
        (240, True)
    ]:

        obj.hide_render = oculto

        obj.keyframe_insert(
            data_path="hide_render",
            frame=frame
        )

# ==================================================
# CONFIGURACION DE RENDER Y VIDEO
# ==================================================

import subprocess
import shutil

scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGBA'

# ==================================================
# MODO PRUEBA - CUATRO IMAGENES
# ==================================================

if MODO_PRUEBA:

    scene.render.resolution_percentage = 25

    for frame in (1, 80, 168, 230):

        scene.frame_set(frame)

        scene.render.filepath = os.path.abspath(
            f"videos/prueba_{frame:03d}.png"
        )

        bpy.ops.render.render(write_still=True)

    print("ANIMAX: PRUEBA TERMINADA")
    sys.exit(0)


# ==================================================
# FUNCION PARA CREAR VIDEO MP4
# ==================================================

def crear_video_mp4(carpeta, destino):

    entrada = os.path.join(
        carpeta,
        "frame_%04d.png"
    )

    comando = [
        "ffmpeg",
        "-y",
        "-framerate", "24",
        "-start_number", "1",
        "-i", entrada,
        "-frames:v", "240",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        destino
    ]

    subprocess.run(comando, check=True)

    if not os.path.exists(destino):
        raise RuntimeError("No se genero el video MP4.")

    if os.path.getsize(destino) == 0:
        raise RuntimeError("El video MP4 esta vacio.")

    print("ANIMAX: VIDEO MP4 CREADO")


# ==================================================
# MODO VISTA PREVIA - MP4
# ==================================================

if MODO_PREVIEW:

    scene.render.resolution_percentage = 50

    carpeta = os.path.abspath("videos/preview_frames")
    os.makedirs(carpeta, exist_ok=True)

    for archivo in os.listdir(carpeta):
        if archivo.endswith(".png"):
            os.remove(os.path.join(carpeta, archivo))

    scene.render.filepath = os.path.join(
        carpeta,
        "frame_"
    )

    print("ANIMAX: RENDERIZANDO VISTA PREVIA")

    bpy.ops.render.render(animation=True)

    crear_video_mp4(
        carpeta,
        os.path.abspath("videos/ANIMAX_corazon_preview.mp4")
    )

    print("ANIMAX: VISTA PREVIA TERMINADA")
    sys.exit(0)


# ==================================================
# RENDER COMPLETO - FULL HD
# ==================================================

scene.render.resolution_percentage = 100

carpeta = os.path.abspath("videos/final_frames")
os.makedirs(carpeta, exist_ok=True)

for archivo in os.listdir(carpeta):
    if archivo.endswith(".png"):
        os.remove(os.path.join(carpeta, archivo))

scene.render.filepath = os.path.join(
    carpeta,
    "frame_"
)

scene.frame_set(1)

print("ANIMAX: INICIANDO RENDER COMPLETO 1080P")

bpy.ops.render.render(animation=True)

crear_video_mp4(
    carpeta,
    os.path.abspath("videos/ANIMAX_corazon_cinematico.mp4")
)

print("ANIMAX: VIDEO TERMINADO")
