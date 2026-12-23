
import bpy
import math
import mathutils
import os
import urllib.request

# ==========================================
# ANIMAX STUDIO - CORAZON 3D REAL
# ==========================================

os.makedirs("videos", exist_ok=True)
os.makedirs("assets", exist_ok=True)

# ==========================================
# DESCARGAR MODELO DESDE GITHUB RELEASES
# ==========================================

modelo_url = (
    "https://github.com/pedrocruzcom872-ai/"
    "ANIMAX-STUDIO/releases/download/v1.0/human-heart.glb"
)

modelo_path = os.path.abspath("assets/human-heart.glb")

if not os.path.exists(modelo_path):
    print("Descargando modelo anatomico 3D...")

    solicitud = urllib.request.Request(
        modelo_url,
        headers={"User-Agent": "ANIMAX-STUDIO"}
    )

    with urllib.request.urlopen(solicitud, timeout=180) as respuesta:
        with open(modelo_path, "wb") as archivo:
            archivo.write(respuesta.read())

if os.path.getsize(modelo_path) < 1000000:
    raise RuntimeError("El modelo 3D descargado parece incompleto.")

print("Modelo descargado:", modelo_path)

# ==========================================
# LIMPIAR ESCENA
# ==========================================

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
# FONDO CINEMATOGRAFICO
# ==========================================

world = bpy.data.worlds.new("ANIMAX_Fondo")
scene.world = world
world.use_nodes = True

world.node_tree.nodes["Background"].inputs["Color"].default_value = (
    0.002, 0.004, 0.012, 1
)

world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.3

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
    raise RuntimeError("No se encontraron mallas en human-heart.glb.")

# ==========================================
# CENTRAR Y AJUSTAR EL MODELO
# ==========================================

puntos = []

for objeto in mallas:
    for esquina in objeto.bound_box:
        puntos.append(objeto.matrix_world @ mathutils.Vector(esquina))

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
dimensiones = maximo - minimo

tamano = max(dimensiones)

if tamano <= 0:
    raise RuntimeError("El modelo tiene dimensiones invalidas.")

escala = 3.0 / tamano

for objeto in mallas:
    objeto.location = (objeto.location - centro) * escala
    objeto.scale *= escala

# ==========================================
# CAMARA AUTOMATICA
# ==========================================

bpy.ops.object.camera_add(location=(0, -9, 1))
camera = bpy.context.object
camera.name = "Camara_ANIMAX"

camera.data.type = 'ORTHO'
camera.data.ortho_scale = 6.0

objetivo = mathutils.Vector((0, 0, 0))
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

# Duracion de la animacion
scene.frame_start = 1
scene.frame_end = 48
scene.render.fps = 24

# Intensidad del latido
latidos = [
    (1,  0.000),
    (5,  0.045),
    (9,  0.000),
    (14, 0.025),
    (20, 0.000),
    (48, 0.000)
]

# Calcular la altura de referencia
altura_minima = min(
    (obj.matrix_world @ mathutils.Vector(v)).z
    for obj in mallas
    for v in obj.bound_box
)

altura_maxima = max(
    (obj.matrix_world @ mathutils.Vector(v)).z
    for obj in mallas
    for v in obj.bound_box
)

altura_total = altura_maxima - altura_minima

# Preparar deformacion localizada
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

        # Mayor movimiento en la parte inferior
        peso = max(0.0, min(1.0, 1.0 - altura))
        peso = peso * peso

        # Contraer lateralmente y elevar ligeramente
        posicion.x *= 1.0 - 0.06 * peso
        posicion.y *= 1.0 - 0.06 * peso

        posicion.z += altura_total * 0.025 * peso

        vertice.co = inversa @ posicion

    # Animar la contraccion
    for frame, intensidad in latidos:

        contraccion.value = intensidad / 0.045

        contraccion.keyframe_insert(
            data_path="value",
            frame=frame
        )

scene.frame_set(1)

print("ANIMAX: CONTRACCION LOCALIZADA CREADA")


# ==========================================
# CONFIGURACION FINAL
# ==========================================

scene.render.image_settings.media_type = 'VIDEO'
scene.render.image_settings.file_format = 'FFMPEG'
scene.render.ffmpeg.format = 'MPEG4'
scene.render.ffmpeg.codec = 'H264'
scene.render.ffmpeg.constant_rate_factor = 'MEDIUM'

scene.render.filepath = os.path.abspath(
    "videos/animax_corazon.mp4"
)

bpy.ops.render.render(animation=True)

if not os.path.exists(scene.render.filepath):
    raise FileNotFoundError(
        "No se genero el video MP4 de ANIMAX STUDIO."
    )

print("ANIMAX STUDIO: CORAZON 3D REAL RENDERIZADO")
print("Video MP4:", scene.render.filepath)
print("Tamano:", os.path.getsize(scene.render.filepath))
