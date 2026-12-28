
import bpy
import math
import os
import mathutils

# ==========================================
# ANIMAX STUDIO - CEREBRO HUMANO 3D
# VERSION 3.0
# MATERIAL NATURAL Y TEXTOS REORGANIZADOS
# COMPATIBLE CON BLENDER 5
# ==========================================

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "assets")
VIDEOS = os.path.join(BASE, "videos")

PRUEBA = os.environ.get("ANIMAX_PRUEBA", "0") == "1"

if PRUEBA:
    FRAMES = os.path.join(VIDEOS, "prueba_frames")
else:
    FRAMES = os.path.join(VIDEOS, "frames")

os.makedirs(ASSETS, exist_ok=True)
os.makedirs(VIDEOS, exist_ok=True)
os.makedirs(FRAMES, exist_ok=True)

MODELO = os.path.join(
    ASSETS,
    "anatomical-human-brain-white.glb"
)

TOTAL_FRAMES = 1440

RANGOS = {
    "1": (1, 480),
    "2": (481, 960),
    "3": (961, 1440)
}

# ==========================================
# CONFIGURAR INTERVALO
# ==========================================

if PRUEBA:

    FRAME_INICIO = int(
        os.environ.get("ANIMAX_FRAME_START", "1")
    )

    FRAME_FINAL = int(
        os.environ.get("ANIMAX_FRAME_END", "48")
    )

    if not (
        1 <= FRAME_INICIO <= FRAME_FINAL <= TOTAL_FRAMES
    ):
        raise ValueError(
            "Intervalo de prueba incorrecto."
        )

else:

    PARTE = os.environ.get("ANIMAX_PARTE", "1")

    FRAME_INICIO = int(
        os.environ.get("ANIMAX_FRAME_START", "1")
    )

    FRAME_FINAL = int(
        os.environ.get("ANIMAX_FRAME_END", "480")
    )

    if PARTE not in RANGOS:
        raise ValueError(
            "Parte de render no valida."
        )

    if (FRAME_INICIO, FRAME_FINAL) != RANGOS[PARTE]:
        raise ValueError(
            "Intervalo de fotogramas incorrecto."
        )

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
    for item in bpy.types.RenderSettings.bl_rna.properties[
        "engine"
    ].enum_items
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
    scene.world = bpy.data.worlds.new(
        "Fondo_ANIMAX"
    )

scene.world.use_nodes = True

fondo = scene.world.node_tree.nodes.get(
    "Background"
)

fondo.inputs["Color"].default_value = (
    0.003,
    0.008,
    0.025,
    1
)

fondo.inputs["Strength"].default_value = 0.25

# ==========================================
# IMPORTAR MODELO EXISTENTE
# ==========================================

bpy.ops.import_scene.gltf(
    filepath=MODELO
)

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
# CALCULAR DIMENSIONES REALES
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

escala = 2.5 / dimension_maxima

# ==========================================
# CONTROLADOR CENTRAL
# ==========================================

bpy.ops.object.empty_add(
    type="PLAIN_AXES",
    location=(0, 0, 0)
)

rotador = bpy.context.object

rotador.name = "Controlador_Giro_360_Cerebro"

trasladar_centro = mathutils.Matrix.Translation(
    -centro
)

for obj in objetos:

    matriz_original = obj.matrix_world.copy()

    matriz_centrada = (
        trasladar_centro @ matriz_original
    )

    obj.parent = rotador

    obj.matrix_world = matriz_centrada

rotador.location = (0, 0, 0)

rotador.scale = (
    escala,
    escala,
    escala
)

bpy.context.view_layer.update()

# ==========================================
# MATERIAL ANATOMICO NATURAL
# CONSERVADO DE VERSION 2.9
# ==========================================

material_cerebro = bpy.data.materials.new(
    "ANIMAX_Tejido_Cerebral_Natural"
)

material_cerebro.diffuse_color = (
    0.42,
    0.20,
    0.20,
    1
)

material_cerebro.use_nodes = True

nodos = material_cerebro.node_tree.nodes
bsdf = nodos.get("Principled BSDF")

if bsdf:

    bsdf.inputs["Base Color"].default_value = (
        0.42,
        0.20,
        0.20,
        1
    )

    bsdf.inputs["Roughness"].default_value = 0.72
    bsdf.inputs["Metallic"].default_value = 0.0

    if "Subsurface Weight" in bsdf.inputs:
        bsdf.inputs["Subsurface Weight"].default_value = 0.06

    elif "Subsurface" in bsdf.inputs:
        bsdf.inputs["Subsurface"].default_value = 0.06

# Aplicar material a todas las mallas

for obj in objetos:

    obj.data.materials.clear()

    obj.data.materials.append(
        material_cerebro
    )

    for poligono in obj.data.polygons:
        poligono.material_index = 0

# ==========================================
# ROTACION 360 MEDIANTE DRIVER
# ==========================================

rotador.rotation_mode = "XYZ"

rotador.rotation_euler = (
    0,
    0,
    0
)

curva_giro = rotador.driver_add(
    "rotation_euler",
    2
)

driver_giro = curva_giro.driver

driver_giro.type = "SCRIPTED"

if PRUEBA:

    intervalo_giro = max(
        FRAME_FINAL - FRAME_INICIO + 1,
        1
    )

    driver_giro.expression = (
        f"6.283185307179586 * "
        f"(frame - {FRAME_INICIO}) / {intervalo_giro}"
    )

else:

    driver_giro.expression = (
        "6.283185307179586 * (frame - 1) / 1440"
    )

# ==========================================
# CAMARA
# ==========================================

bpy.ops.object.camera_add(
    location=(0, -8.2, 0.35)
)

camera = bpy.context.object

camera.name = "Camara_Cerebro_360"

scene.camera = camera

camera.data.lens = 42

def mirar_al_punto(objeto, punto):

    direccion = (
        mathutils.Vector(punto)
        - objeto.location
    )

    objeto.rotation_euler = (
        direccion.to_track_quat(
            "-Z",
            "Y"
        ).to_euler()
    )

mirar_al_punto(
    camera,
    (0, 0, 0)
)

# ==========================================
# ILUMINACION CINEMATOGRAFICA
# CONSERVADA DE VERSION 2.9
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

    direccion = (
        mathutils.Vector((0, 0, 0))
        - luz.location
    )

    luz.rotation_euler = (
        direccion.to_track_quat(
            "-Z",
            "Y"
        ).to_euler()
    )

    return luz

crear_luz(
    "Luz_Principal_Suave",
    (0, -4, 5),
    650,
    (1.0, 0.78, 0.72),
    5
)

crear_luz(
    "Luz_Relleno_Neutral",
    (-4, -2, 1),
    300,
    (0.85, 0.72, 0.72),
    4
)

crear_luz(
    "Luz_Contorno",
    (3, 2, 3),
    450,
    (0.70, 0.55, 0.65),
    4
)

# ==========================================
# MATERIALES DE TEXTO
# ==========================================

def crear_material_luminoso(nombre, color):

    material = bpy.data.materials.new(nombre)

    material.diffuse_color = (
        *color,
        1
    )

    material.use_nodes = True

    nodos = material.node_tree.nodes
    enlaces = material.node_tree.links

    nodos.clear()

    emision = nodos.new(
        "ShaderNodeEmission"
    )

    emision.inputs["Color"].default_value = (
        *color,
        1
    )

    emision.inputs["Strength"].default_value = 1.2

    salida = nodos.new(
        "ShaderNodeOutputMaterial"
    )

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
# DISTRIBUCION PROFESIONAL DE TEXTOS
# VERSION 3.0
# ==========================================

Y_TITULO = 0.76
Y_DESCRIPCION = 0.60

TAMANO_TITULO = 0.14
TAMANO_DESCRIPCION = 0.075

TAMANO_INTRO = 0.145
TAMANO_INTRO_SUBTITULO = 0.085

# ==========================================
# CREAR TEXTO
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

    texto.data.materials.append(
        material
    )

    texto.parent = camera

    texto.location = posicion

    texto.rotation_euler = (
        0,
        0,
        0
    )

    return texto

# ==========================================
# VISIBILIDAD MEDIANTE DRIVER
# ==========================================

def mostrar_texto(
    texto,
    inicio,
    final
):

    curva = texto.driver_add(
        "hide_render"
    )

    driver = curva.driver

    driver.type = "SCRIPTED"

    driver.expression = (
        f"(frame < {inicio}) or (frame > {final})"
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
        (0, Y_TITULO, -4),
        TAMANO_TITULO,
        AZUL
    )

    texto_descripcion = crear_texto(
        "Descripcion_" + str(inicio),
        descripcion,
        (0, Y_DESCRIPCION, -4),
        TAMANO_DESCRIPCION,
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
    (0, Y_TITULO, -4),
    TAMANO_INTRO,
    AZUL
)

intro_subtitulo = crear_texto(
    "INTRO_CEREBRO",
    "CEREBRO HUMANO 3D",
    (0, Y_DESCRIPCION, -4),
    TAMANO_INTRO_SUBTITULO,
    BLANCO
)

mostrar_texto(
    intro,
    1,
    168
)

mostrar_texto(
    intro_subtitulo,
    1,
    168
)

# ==========================================
# MOMENTO 1
# ==========================================

crear_momento(
    "EL CENTRO DE CONTROL",
    "Coordina numerosas funciones del organismo.",
    169,
    360
)

# ==========================================
# MOMENTO 2
# ==========================================

crear_momento(
    "REGIONES DEL CEREBRO",
    "Distintas regiones trabajan de manera coordinada.",
    361,
    552
)

# ==========================================
# MOMENTO 3
# ==========================================

crear_momento(
    "MILLONES DE NEURONAS",
    "Las neuronas reciben y transmiten informacion.",
    553,
    744
)

# ==========================================
# MOMENTO 4
# ==========================================

crear_momento(
    "MEMORIA Y APRENDIZAJE",
    "El cerebro participa en recordar y aprender.",
    745,
    936
)

# ==========================================
# MOMENTO 5
# ==========================================

crear_momento(
    "MOVIMIENTO Y SENSACIONES",
    "Procesa informacion y coordina respuestas.",
    937,
    1128
)

# ==========================================
# MOMENTO 6
# ==========================================

crear_momento(
    "FUNCIONES VITALES",
    "Participa en la respiracion y el ritmo cardiaco.",
    1129,
    1320
)

# ==========================================
# CIERRE
# ==========================================

cierre = crear_texto(
    "CIERRE_ANIMAX",
    "ANIMAX WORLD",
    (0, Y_TITULO, -4),
    TAMANO_INTRO,
    AZUL
)

cierre_subtitulo = crear_texto(
    "CIERRE_CIENCIA",
    "DESCUBRE MAS CIENCIA",
    (0, Y_DESCRIPCION, -4),
    TAMANO_INTRO_SUBTITULO,
    BLANCO
)

mostrar_texto(
    cierre,
    1321,
    1440
)

mostrar_texto(
    cierre_subtitulo,
    1321,
    1440
)

# ==========================================
# CONFIGURAR SALIDA
# ==========================================

scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.render.use_file_extension = True

scene.render.filepath = os.path.join(
    FRAMES,
    "ANIMAX_cerebro_"
)

scene.frame_set(FRAME_INICIO)

# ==========================================
# INFORMACION
# ==========================================

print("======================================")
print("ANIMAX STUDIO - CEREBRO HUMANO 3D")
print("VERSION 3.0")

if PRUEBA:
    print("MODO: PRUEBA CORTA")
    print("ROTACION: 360 GRADOS EN 48 FOTOGRAMAS")
else:
    print("MODO: RENDER POR PARTES")
    print("ROTACION: 360 GRADOS EN 1440 FOTOGRAMAS")

print("Fotogramas:", FRAME_INICIO, "-", FRAME_FINAL)
print("Resolucion: 960x540")
print("FPS: 24")
print("Modelo GLB existente: ACTIVADO")
print("Material natural: CONSERVADO")
print("Iluminacion: CONSERVADA")
print("Centrado: ACTIVADO")
print("Controlador de giro: ACTIVADO")
print("Textos reorganizados: VERSION 3.0")
print("======================================")

# ==========================================
# RENDER
# ==========================================

print("Iniciando render...")

bpy.ops.render.render(
    animation=True
)

# ==========================================
# VALIDAR RESULTADOS
# ==========================================

faltantes = []

for numero in range(FRAME_INICIO, FRAME_FINAL + 1):

    archivo = os.path.join(
        FRAMES,
        "ANIMAX_cerebro_{:04d}.png".format(numero)
    )

    if not os.path.isfile(archivo):
        faltantes.append(numero)

if faltantes:
    raise RuntimeError(
        "Render incompleto. Faltan fotogramas: {}".format(
            faltantes[:20]
        )
    )

print("======================================")
print("RENDER COMPLETADO CORRECTAMENTE")
print("Fotogramas verificados:", FRAME_FINAL - FRAME_INICIO + 1)
print("======================================")
