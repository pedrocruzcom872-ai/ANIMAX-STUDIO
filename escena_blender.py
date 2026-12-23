import bpy
import math
import mathutils
import os
import urllib.request

# ==========================================
# ANIMAX STUDIO - CORAZON CINEMATICO
# ==========================================

os.makedirs("videos", exist_ok=True)
os.makedirs("assets", exist_ok=True)

modelo_url = (
    "https://github.com/pedrocruzcom872-ai/"
    "ANIMAX-STUDIO/releases/download/v1.0/human-heart.glb"
)

modelo_path = os.path.abspath("assets/human-heart.glb")

if not os.path.exists(modelo_path):
    print("ANIMAX: Descargando modelo anatomico")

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
    raise RuntimeError("El modelo 3D parece incompleto.")

# ==========================================
# LIMPIAR ESCENA
# ==========================================

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

scene = bpy.context.scene

try:
    scene.render.engine = 'BLENDER_EEVEE_NEXT'
except Exception:
    scene.render.engine = 'BLENDER_EEVEE'

if hasattr(scene, "eevee"):
    if hasattr(scene.eevee, "taa_render_samples"):
        scene.eevee.taa_render_samples = 64

scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100

scene.view_settings.view_transform = 'AgX'

scene.frame_start = 1
scene.frame_end = 240
scene.render.fps = 24

# ==========================================
# FONDO CINEMATOGRAFICO
# ==========================================

world = bpy.data.worlds.new("ANIMAX_Fondo")
scene.world = world
world.use_nodes = True

world.node_tree.nodes["Background"].inputs[
    "Color"
].default_value = (0.002, 0.004, 0.012, 1)

world.node_tree.nodes["Background"].inputs[
    "Strength"
].default_value = 0.3

# ==========================================
# IMPORTAR CORAZON GLB
# ==========================================

antes = set(bpy.context.scene.objects)

bpy.ops.import_scene.gltf(filepath=modelo_path)

importados = [
    objeto for objeto in bpy.context.scene.objects
    if objeto not in antes
]

mallas = [
    objeto for objeto in importados
    if objeto.type == 'MESH'
]

if not mallas:
    raise RuntimeError("No se encontraron mallas.")

# ==========================================
# CENTRAR Y AJUSTAR EL MODELO
# ==========================================

puntos = []

for objeto in mallas:
    for esquina in objeto.bound_box:
        puntos.append(
            objeto.matrix_world @ mathutils.Vector(esquina)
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
    objeto for objeto in importados
    if objeto.parent not in importados
]

for objeto in raices:
    objeto.matrix_world = (
        transformacion @ objeto.matrix_world
    )

bpy.context.view_layer.update()

# ==========================================
# CAMARA CINEMATOGRAFICA
# ==========================================

bpy.ops.object.camera_add(location=(0, -9, 1))

camera = bpy.context.object
camera.name = "Camara_ANIMAX"
camera.data.type = 'ORTHO'
camera.data.ortho_scale = 6.0

scene.camera = camera

objetivo = mathutils.Vector((0, 0, 0))

# Orbita y acercamiento durante la escena.

for frame, angulo, zoom in [
    (1, -12, 6.0),
    (49, -12, 6.0),
    (96, -8, 6.0),
    (168, 0, 5.2),
    (216, 15, 5.5),
    (240, 15, 5.5)
]:
    angulo_rad = math.radians(angulo)

    camera.location = (
        9 * math.sin(angulo_rad),
        -9 * math.cos(angulo_rad),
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

# ==========================================
# ILUMINACION CINEMATOGRAFICA
# ==========================================

def luz_area(nombre, ubicacion, energia, color, tamano):
    bpy.ops.object.light_add(
        type='AREA', location=ubicacion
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

luz_area(
    "Luz_Principal",
    (-3, -4, 4),
    1200,
    (1.0, 0.65, 0.60),
    4
)

luz_area(
    "Luz_Frontal",
    (2, -4, 1),
    700,
    (0.35, 0.48, 1.0),
    3
)

luz_area(
    "Luz_Trasera",
    (0, 2, 3),
    1400,
    (1.0, 0.08, 0.12),
    3
)

# ==========================================
# ANIMACION - LATIDO DEL CORAZON
# ==========================================

puntos = []

for objeto in mallas:
    for esquina in objeto.bound_box:
        puntos.append(
            objeto.matrix_world @ mathutils.Vector(esquina)
        )

altura_minima = min(p.z for p in puntos)
altura_maxima = max(p.z for p in puntos)
altura_total = altura_maxima - altura_minima

# Un ciclo de un segundo, repetido durante la escena.

ciclo = [
    (0, 0.0),
    (3, 1.0),
    (6, 0.15),
    (9, 0.55),
    (13, 0.0)
]

for objeto in mallas:

    if objeto.data.users > 1:
        objeto.data = objeto.data.copy()

    if objeto.data.shape_keys:
        print("ANIMAX: Malla con formas existentes:", objeto.name)
        continue

    objeto.shape_key_add(name="Base_ANIMAX")

    contraccion = objeto.shape_key_add(
        name="Contraccion_ANIMAX"
    )

    matriz = objeto.matrix_world.copy()
    inversa = matriz.inverted()

    for vertice in contraccion.data:
        posicion = matriz @ vertice.co

        if altura_total > 0:
            altura = (
                posicion.z - altura_minima
            ) / altura_total
        else:
            altura = 0.0

        peso = max(0.0, min(1.0, 1.0 - altura))
        peso = peso * peso

        posicion.x *= 1.0 - 0.06 * peso
        posicion.y *= 1.0 - 0.06 * peso
        posicion.z += altura_total * 0.025 * peso

        vertice.co = inversa @ posicion

    for inicio in range(1, 241, 24):
        for desplazamiento, intensidad in ciclo:
            frame = inicio + desplazamiento

            if frame <= 240:
                contraccion.value = intensidad
                contraccion.keyframe_insert(
                    data_path="value", frame=frame
                )

# ==========================================
# PRESENTACION Y CIERRE DEL ESTUDIO
# ==========================================

material_texto = bpy.data.materials.new("ANIMAX_Texto")
material_texto.use_nodes = True

nodos = material_texto.node_tree.nodes
principled = nodos.get("Principled BSDF")

principled.inputs["Base Color"].default_value = (
    0.15, 0.75, 1.0, 1
)

def crear_titulo(nombre, texto, tamano, altura):
    bpy.ops.object.text_add()

    objeto = bpy.context.object
    objeto.name = nombre
    objeto.data.body = texto
    objeto.data.align_x = 'CENTER'
    objeto.data.align_y = 'CENTER'
    objeto.data.size = tamano
    objeto.data.materials.append(material_texto)

    objeto.parent = camera
    objeto.location = (0, altura, -5)
    objeto.rotation_euler = (0, 0, 0)

    return objeto

titulo = crear_titulo(
    "Titulo_ANIMAX", "ANIMAX STUDIO", 0.5, 0.15
)

subtitulo = crear_titulo(
    "Subtitulo_ANIMAX", "CORAZON 3D", 0.22, -0.4
)

# Mostrar el titulo al inicio y al final.

for objeto in [titulo, subtitulo]:
    for frame, oculto in [
        (1, False),
        (48, False),
        (49, True),
        (216, True),
        (217, False),
        (240, False)
    ]:
        objeto.hide_render = oculto
        objeto.keyframe_insert(
            data_path="hide_render", frame=frame
        )

# Mostrar el corazon durante la escena central.

for objeto in mallas:
    for frame, oculto in [
        (1, True),
        (48, True),
        (49, False),
        (216, False),
        (217, True),
        (240, True)
    ]:
        objeto.hide_render = oculto
        objeto.keyframe_insert(
            data_path="hide_render", frame=frame
        )

# ==========================================
# CONFIGURACION FINAL - VIDEO MP4
# ==========================================

import sys

if "--prueba" in sys.argv:
    scene.render.image_settings.file_format = 'PNG'
    scene.render.resolution_percentage = 25

    for frame in (1, 80, 168, 230):
        scene.frame_set(frame)
        scene.render.filepath = os.path.abspath(
            f"videos/prueba_{frame:03d}.png"
        )
        bpy.ops.render.render(write_still=True)

    print("ANIMAX: PRUEBA TERMINADA")
    sys.exit(0)

scene.frame_set(1)

scene.render.image_settings.file_format = 'FFMPEG'
scene.render.ffmpeg.format = 'MPEG4'
scene.render.ffmpeg.codec = 'H264'
scene.render.ffmpeg.constant_rate_factor = 'HIGH'
scene.render.ffmpeg.ffmpeg_preset = 'GOOD'

scene.render.filepath = os.path.abspath(
    "videos/ANIMAX_corazon_cinematico.mp4"
)

print("ANIMAX: INICIANDO RENDER COMPLETO")

bpy.ops.render.render(animation=True)

print("ANIMAX: VIDEO TERMINADO")
