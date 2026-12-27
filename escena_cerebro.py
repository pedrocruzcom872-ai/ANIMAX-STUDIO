
import bpy
import math
import os
import mathutils

# ==========================================
# ANIMAX STUDIO - CEREBRO HUMANO 3D
# Version 2.6 - GIRO 360 Y CENTRADO CORREGIDOS
# COMPATIBLE BLENDER 5
# ==========================================

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "assets")
VIDEOS = os.path.join(BASE, "videos")
FRAMES = os.path.join(VIDEOS, "frames")

os.makedirs(ASSETS, exist_ok=True)
os.makedirs(VIDEOS, exist_ok=True)
os.makedirs(FRAMES, exist_ok=True)

MODELO = os.path.join(
    ASSETS,
    "anatomical-human-brain-white.glb"
)

PARTE = os.environ.get("ANIMAX_PARTE", "1")
FRAME_INICIO = int(os.environ.get("ANIMAX_FRAME_START", "1"))
FRAME_FINAL = int(os.environ.get("ANIMAX_FRAME_END", "480"))

RANGOS = {
    "1": (1, 480),
    "2": (481, 960),
    "3": (961, 1440)
}

if PARTE not in RANGOS:
    raise ValueError("Parte de render no valida.")

if (FRAME_INICIO, FRAME_FINAL) != RANGOS[PARTE]:
    raise ValueError("Intervalo de fotogramas incorrecto.")

if not os.path.isfile(MODELO):
    raise FileNotFoundError(
        "No se encontro el modelo: " + MODELO
    )

# ==========================================
# LIMPIAR ESCENA
# ==========================================

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

scene = bpy.context.scene

# ==========================================
# CONFIGURACION DEL MOTOR
# ==========================================

motores = {
    item.identifier
    for item in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items
}

if "BLENDER_EEVEE_NEXT" in motores:
    scene.render.engine = "BLENDER_EEVEE_NEXT"
elif "BLENDER_EEVEE" in motores:
    scene.render.engine = "BLENDER_EEVEE"
else:
    raise RuntimeError(
        "No se encontro un motor EEVEE compatible."
    )

scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 50
scene.render.fps = 24

scene.frame_start = FRAME_INICIO
scene.frame_end = FRAME_FINAL

scene.render.film_transparent = False
scene.view_settings.view_transform = "AgX"

# ==========================================
# FONDO OSCURO
# ==========================================

if scene.world is None:
    scene.world = bpy.data.worlds.new("Fondo_ANIMAX")

scene.world.use_nodes = True

fondo = scene.world.node_tree.nodes.get("Background")
fondo.inputs["Color"].default_value = (
    0.003, 0.008, 0.025, 1
)
fondo.inputs["Strength"].default_value = 0.25

# ==========================================
# IMPORTAR CEREBRO 3D EXISTENTE
# ==========================================

bpy.ops.import_scene.gltf(filepath=MODELO)

objetos = [
    obj for obj in scene.objects
    if obj.type == "MESH"
]

if not objetos:
    raise RuntimeError(
        "El modelo GLB no contiene mallas 3D."
    )

bpy.context.view_layer.update()

# ==========================================
# CENTRAR Y ESCALAR MODELO
# ==========================================

esquinas = []

for obj in objetos:
    for esquina in obj.bound_box:
        esquinas.append(
            obj.matrix_world @ mathutils.Vector(esquina)
        )

minimo = mathutils.Vector((
    min(p.x for p in esquinas),
    min(p.y for p in esquinas),
    min(p.z for p in esquinas)
))

maximo = mathutils.Vector((
    max(p.x for p in esquinas),
    max(p.y for p in esquinas),
    max(p.z for p in esquinas)
))

centro = (minimo + maximo) / 2
dimensiones = maximo - minimo
dimension_maxima = max(dimensiones)

if dimension_maxima <= 0:
    raise RuntimeError(
        "El modelo tiene dimensiones incorrectas."
    )

escala = 2.7 / dimension_maxima

# ==========================================
# CONTROLADOR CENTRAL DEL MODELO
# ==========================================

bpy.ops.object.empty_add(
    type="PLAIN_AXES",
    location=(0, 0, 0)
)

rotador = bpy.context.object
rotador.name = "Controlador_Giro_360_Cerebro"

# Centrar cada malla conservando su transformacion.

trasladar_centro = mathutils.Matrix.Translation(-centro)

for obj in objetos:

    matriz_original = obj.matrix_world.copy()

    matriz_centrada = (
        trasladar_centro @ matriz_original
    )

    obj.parent = rotador
    obj.matrix_world = matriz_centrada

# Escalar todo el conjunto desde el origen central.

rotador.location = (0, 0, 0)
rotador.scale = (escala, escala, escala)

bpy.context.view_layer.update()

# ==========================================
# MATERIAL ANATOMICO DEL CEREBRO
# ==========================================

material_cerebro = bpy.data.materials.new(
    "ANIMAX_Tejido_Cerebral_Natural"
)

material_cerebro.diffuse_color = (
    0.58, 0.39, 0.36, 1
)

material_cerebro.use_nodes = True

nodos = material_cerebro.node_tree.nodes
bsdf = nodos.get("Principled BSDF")

if bsdf:
    bsdf.inputs["Base Color"].default_value = (
        0.58, 0.39, 0.36, 1
    )

    bsdf.inputs["Roughness"].default_value = 0.68
    bsdf.inputs["Metallic"].default_value = 0.0

    if "Subsurface Weight" in bsdf.inputs:
        bsdf.inputs["Subsurface Weight"].default_value = 0.08

    elif "Subsurface" in bsdf.inputs:
        bsdf.inputs["Subsurface"].default_value = 0.08

for obj in objetos:
    obj.data.materials.clear()
    obj.data.materials.append(material_cerebro)

# ==========================================
# FUNCION DE INTERPOLACION BLENDER 5
# ==========================================

def configurar_interpolacion(objeto, tipo):

    if not objeto.animation_data:
        return

    action = objeto.animation_data.action

    if not action:
        return

    try:
        slot = objeto.animation_data.action_slot

        if slot is None:
            return

        for capa in action.layers:
            for tira in capa.strips:

                bolsa = tira.channelbag(
                    slot,
                    ensure=False
                )

                if bolsa is None:
                    continue

                for curva in bolsa.fcurves:
                    for punto in curva.keyframe_points:
                        punto.interpolation = tipo

    except (AttributeError, TypeError, RuntimeError) as error:

        print(
            "Aviso: no se pudo configurar una curva:",
            str(error)
        )

# ==========================================
# ROTACION COMPLETA DE 360 GRADOS
# ==========================================

rotador.rotation_mode = "XYZ"

rotador.rotation_euler = (0, 0, 0)

rotador.keyframe_insert(
    data_path="rotation_euler",
    frame=1,
    group="Giro_360"
)

rotador.rotation_euler = (
    0,
    0,
    math.tau
)

rotador.keyframe_insert(
    data_path="rotation_euler",
    frame=1440,
    group="Giro_360"
)

configurar_interpolacion(
    rotador,
    "LINEAR"
)

# ==========================================
# CAMARA FIJA Y CENTRADA
# ==========================================

bpy.ops.object.camera_add(
    location=(0, -8.2, 0.35)
)

camera = bpy.context.object
camera.name = "Camara_Cerebro_360"

scene.camera = camera
camera.data.lens = 42

def mirar_al_centro(objeto):

    direccion = (
        mathutils.Vector((0, 0, 0))
        - objeto.location
    )

    objeto.rotation_euler = (
        direccion.to_track_quat("-Z", "Y").to_euler()
    )

mirar_al_centro(camera)

# ==========================================
# ILUMINACION SUAVE Y CINEMATOGRAFICA
# ==========================================

def crear_luz(
    nombre,
    ubicacion,
    potencia,
    color,
    tamano
):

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
        mathutils.Vector((0, 0, 0))
        - luz.location
    ).to_track_quat("-Z", "Y").to_euler()

    return luz

crear_luz(
    "Luz_Principal_Suave",
    (0, -4, 5),
    1100,
    (1.0, 0.82, 0.72),
    5
)

crear_luz(
    "Luz_Relleno_Neutral",
    (-4, -2, 1),
    750,
    (0.75, 0.82, 1.0),
    4
)

crear_luz(
    "Luz_Contorno",
    (3, 2, 3),
    1000,
    (0.55, 0.72, 1.0),
    4
)

# ==========================================
# MATERIALES LUMINOSOS PARA TEXTOS
# ==========================================

def crear_material_luminoso(nombre, color):

    material = bpy.data.materials.new(nombre)
    material.diffuse_color = (*color, 1)
    material.use_nodes = True

    nodos = material.node_tree.nodes
    enlaces = material.node_tree.links

    nodos.clear()

    emision = nodos.new("ShaderNodeEmission")

    emision.inputs["Color"].default_value = (
        *color, 1
    )

    emision.inputs["Strength"].default_value = 1.2

    salida = nodos.new("ShaderNodeOutputMaterial")

    enlaces.new(
        emision.outputs["Emission"],
        salida.inputs["Surface"]
    )

    return material

AZUL = crear_material_luminoso(
    "ANIMAX_Azul",
    (0.0, 0.75, 1.0)
)

BLANCO = crear_material_luminoso(
    "ANIMAX_Blanco",
    (0.90, 0.94, 1.0)
)

# ==========================================
# TEXTOS EN PANTALLA
# ==========================================

def crear_texto(
    nombre,
    contenido,
    posicion,
    tamano,
    material
):

    bpy.ops.object.text_add()

    texto = bpy.context.object
    texto.name = nombre
    texto.data.body = contenido
    texto.data.size = tamano
    texto.data.align_x = "CENTER"
    texto.data.align_y = "CENTER"
    texto.data.extrude = 0

    texto.data.materials.append(material)

    texto.parent = camera
    texto.location = posicion
    texto.rotation_euler = (0, 0, 0)

    return texto

# ==========================================
# VISIBILIDAD DE TEXTOS
# ==========================================

def mostrar_texto(texto, inicio, final):

    texto.hide_render = True

    texto.keyframe_insert(
        data_path="hide_render",
        frame=1
    )

    texto.hide_render = False

    texto.keyframe_insert(
        data_path="hide_render",
        frame=inicio
    )

    texto.hide_render = True

    texto.keyframe_insert(
        data_path="hide_render",
        frame=final + 1
    )

    configurar_interpolacion(
        texto,
        "CONSTANT"
    )

# ==========================================
# TITULOS Y DESCRIPCIONES
# ==========================================

def crear_momento(
    titulo,
    descripcion,
    inicio,
    final
):

    texto_titulo = crear_texto(
        "Titulo_" + str(inicio),
        titulo,
        (0, 0.73, -4),
        0.17,
        AZUL
    )

    texto_descripcion = crear_texto(
        "Descripcion_" + str(inicio),
        descripcion,
        (0, 0.48, -4),
        0.105,
        BLANCO
    )

    mostrar_texto(
        texto_titulo,
        inicio,
        final
    )

    mostrar_texto(
        texto_descripcion,
        inicio,
        final
    )

# ==========================================
# INTRODUCCION
# ==========================================

intro = crear_texto(
    "ANIMAX_STUDIO",
    "ANIMAX STUDIO",
    (0, 0.72, -4),
    0.22,
    AZUL
)

intro_subtitulo = crear_texto(
    "INTRO_CEREBRO",
    "CEREBRO HUMANO 3D",
    (0, 0.46, -4),
    0.13,
    BLANCO
)

mostrar_texto(intro, 1, 168)
mostrar_texto(intro_subtitulo, 1, 168)

# ==========================================
# MOMENTO 1 - CENTRO DE CONTROL
# ==========================================

crear_momento(
    "EL CENTRO DE CONTROL",
    "Coordina numerosas funciones del organismo.",
    169,
    360
)

# ==========================================
# MOMENTO 2 - REGIONES
# ==========================================

crear_momento(
    "REGIONES DEL CEREBRO",
    "Distintas regiones trabajan de manera coordinada.",
    361,
    552
)

# ==========================================
# MOMENTO 3 - NEURONAS
# ==========================================

crear_momento(
    "MILLONES DE NEURONAS",
    "Las neuronas reciben y transmiten informacion.",
    553,
    744
)

# ==========================================
# MOMENTO 4 - MEMORIA
# ==========================================

crear_momento(
    "MEMORIA Y APRENDIZAJE",
    "El cerebro participa en recordar y aprender.",
    745,
    936
)

# ==========================================
# MOMENTO 5 - MOVIMIENTO
# ==========================================

crear_momento(
    "MOVIMIENTO Y SENSACIONES",
    "Procesa informacion y coordina respuestas.",
    937,
    1128
)

# ==========================================
# MOMENTO 6 - FUNCIONES VITALES
# ==========================================

crear_momento(
    "FUNCIONES VITALES",
    "Participa en la respiracion y el ritmo cardiaco.",
    1129,
    1320
)

# ==========================================
# CIERRE ANIMAX WORLD
# ==========================================

cierre = crear_texto(
    "CIERRE_ANIMAX",
    "ANIMAX WORLD",
    (0, 0.72, -4),
    0.24,
    AZUL
)

cierre_subtitulo = crear_texto(
    "CIERRE_CIENCIA",
    "DESCUBRE MAS CIENCIA",
    (0, 0.46, -4),
    0.13,
    BLANCO
)

mostrar_texto(cierre, 1321, 1440)
mostrar_texto(cierre_subtitulo, 1321, 1440)

# ==========================================
# CONFIGURAR SALIDA PNG
# ==========================================

scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.render.use_file_extension = True

scene.render.filepath = os.path.join(
    FRAMES,
    "ANIMAX_cerebro_"
)

scene.frame_set(FRAME_INICIO)

print("======================================")
print("ANIMAX STUDIO - CEREBRO HUMANO 3D")
print("VERSION 2.6")
print("Parte:", PARTE)
print("Fotogramas:", FRAME_INICIO, "-", FRAME_FINAL)
print("Resolucion: 960x540")
print("FPS: 24")
print("Formato: PNG")
print("Modelo GLB existente: ACTIVADO")
print("Material anatomico: ACTIVADO")
print("Centrado desde el origen: ACTIVADO")
print("Rotacion 360 lineal: ACTIVADA")
print("Camara fija y centrada: ACTIVADA")
print("Textos superiores: ACTIVADOS")
print("Render por 3 partes: ACTIVADO")
print("Iniciando render...")
print("======================================")

bpy.ops.render.render(animation=True)

print("PARTE", PARTE, "COMPLETADA.")
