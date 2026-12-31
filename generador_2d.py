
import os
import math
import numpy as np

from PIL import Image, ImageDraw, ImageFilter
from moviepy import VideoClip

from planificador_escenas import (
    crear_plan,
    mostrar_plan
)

# ==========================================
# ANIMAX STUDIO - GENERADOR 2D
# VERSION 4.0
# ==========================================

VERSION = "4.0"

WIDTH = 1280
HEIGHT = 720
FPS = 24


# ==========================================
# CONFIGURACION
# ==========================================

def obtener_configuracion():

    tema = os.environ.get(
        "ANIMAX_TEMA",
        "El universo"
    ).strip()

    duracion = int(
        os.environ.get("ANIMAX_DURACION", "10")
    )

    if not tema:
        raise ValueError("Debes indicar un tema.")

    if not 5 <= duracion <= 60:
        raise ValueError("Duracion no valida.")

    return tema, duracion


# ==========================================
# FONDO
# ==========================================

def crear_fondo(color_superior, color_inferior):

    imagen = Image.new(
        "RGB",
        (WIDTH, HEIGHT)
    )

    draw = ImageDraw.Draw(imagen)

    for y in range(HEIGHT):

        factor = y / HEIGHT

        color = tuple(
            int(
                color_superior[i] * (1 - factor)
                + color_inferior[i] * factor
            )
            for i in range(3)
        )

        draw.line(
            (0, y, WIDTH, y),
            fill=color
        )

    return imagen.convert("RGBA")


# ==========================================
# VISUAL: ESPACIO
# ==========================================

def escena_espacio(t):

    imagen = crear_fondo(
        (3, 5, 25),
        (12, 10, 55)
    )

    draw = ImageDraw.Draw(imagen)

    for i in range(130):

        x = (i * 173 + 37) % WIDTH
        y = (i * 97 + 19) % HEIGHT

        brillo = int(
            130 + 100 * abs(math.sin(t * 2 + i))
        )

        draw.ellipse(
            (x, y, x + 3, y + 3),
            fill=(brillo, brillo, 255, 255)
        )

    return imagen


# ==========================================
# VISUAL: PLANETAS
# ==========================================

def escena_planetas(t):

    imagen = escena_espacio(t)

    draw = ImageDraw.Draw(imagen)

    radio = 115 + int(5 * math.sin(t * 2))

    draw.ellipse(
        (
            640 - radio,
            350 - radio,
            640 + radio,
            350 + radio
        ),
        fill=(35, 100, 190, 255),
        outline=(130, 210, 255, 255),
        width=5
    )

    draw.ellipse(
        (565, 280, 625, 335),
        fill=(70, 160, 190, 255)
    )

    draw.ellipse(
        (675, 375, 720, 415),
        fill=(30, 65, 130, 255)
    )

    orbita = Image.new(
        "RGBA",
        (WIDTH, HEIGHT),
        (0, 0, 0, 0)
    )

    od = ImageDraw.Draw(orbita)

    od.ellipse(
        (400, 285, 880, 420),
        outline=(100, 190, 255, 220),
        width=3
    )

    return Image.alpha_composite(
        imagen,
        orbita
    )


# ==========================================
# VISUAL: ESTRELLAS
# ==========================================

def escena_estrellas(t):

    imagen = crear_fondo(
        (5, 5, 35),
        (35, 10, 75)
    )

    draw = ImageDraw.Draw(imagen)

    for i in range(45):

        x = (i * 139 + 50) % WIDTH
        y = (i * 83 + 70) % HEIGHT

        radio = 3 + int(
            3 * abs(math.sin(t * 2 + i))
        )

        draw.ellipse(
            (
                x - radio,
                y - radio,
                x + radio,
                y + radio
            ),
            fill=(180, 210, 255, 255)
        )

    centro = (
        640 + int(15 * math.sin(t)),
        350
    )

    draw.ellipse(
        (
            centro[0] - 100,
            centro[1] - 100,
            centro[0] + 100,
            centro[1] + 100
        ),
        fill=(255, 150, 50, 255),
        outline=(255, 220, 130, 255),
        width=5
    )

    return imagen


# ==========================================
# VISUAL: DINOSAURIOS
# ==========================================

def escena_dinosaurios(t):

    imagen = crear_fondo(
        (100, 175, 220),
        (210, 190, 120)
    )

    draw = ImageDraw.Draw(imagen)

    draw.ellipse(
        (930, 80, 1070, 220),
        fill=(255, 205, 90, 255)
    )

    draw.polygon(
        [
            (0, 480),
            (250, 190),
            (500, 480),
            (750, 240),
            (1100, 490),
            (1280, 350),
            (1280, 720),
            (0, 720)
        ],
        fill=(75, 110, 85, 255)
    )

    draw.rectangle(
        (0, 510, WIDTH, HEIGHT),
        fill=(65, 105, 55, 255)
    )

    movimiento = int(12 * math.sin(t * 3))
    cuerpo_y = 410 + movimiento

    draw.polygon(
        [
            (460, cuerpo_y),
            (290, cuerpo_y - 45),
            (345, cuerpo_y + 35)
        ],
        fill=(45, 105, 65, 255)
    )

    draw.ellipse(
        (
            380,
            cuerpo_y - 100,
            770,
            cuerpo_y + 100
        ),
        fill=(55, 135, 75, 255)
    )

    draw.polygon(
        [
            (670, cuerpo_y - 70),
            (750, cuerpo_y - 180),
            (820, cuerpo_y - 160),
            (760, cuerpo_y + 5)
        ],
        fill=(55, 135, 75, 255)
    )

    draw.ellipse(
        (
            745,
            cuerpo_y - 225,
            900,
            cuerpo_y - 130
        ),
        fill=(65, 150, 85, 255)
    )

    draw.ellipse(
        (
            850,
            cuerpo_y - 200,
            870,
            cuerpo_y - 180
        ),
        fill=(15, 20, 15, 255)
    )

    paso = int(10 * math.sin(t * 5))

    draw.rectangle(
        (
            440,
            cuerpo_y + 60,
            500,
            cuerpo_y + 180 + paso
        ),
        fill=(45, 105, 60, 255)
    )

    draw.rectangle(
        (
            650,
            cuerpo_y + 60,
            710,
            cuerpo_y + 180 - paso
        ),
        fill=(45, 105, 60, 255)
    )

    return imagen


# ==========================================
# VISUAL: CORAZON
# ==========================================

def escena_corazon(t):

    imagen = crear_fondo(
        (25, 5, 20),
        (65, 5, 30)
    )

    pulso = 1 + 0.09 * math.sin(
        t * math.pi * 2
    )

    puntos = []

    for i in range(300):

        a = 2 * math.pi * i / 300

        x = 16 * math.sin(a) ** 3

        y = (
            13 * math.cos(a)
            - 5 * math.cos(2 * a)
            - 2 * math.cos(3 * a)
            - math.cos(4 * a)
        )

        px = 640 + x * 13 * pulso
        py = 365 - y * 13 * pulso

        puntos.append((px, py))

    glow = Image.new(
        "RGBA",
        (WIDTH, HEIGHT),
        (0, 0, 0, 0)
    )

    gd = ImageDraw.Draw(glow)

    gd.ellipse(
        (390, 160, 890, 600),
        fill=(255, 0, 50, 90)
    )

    glow = glow.filter(
        ImageFilter.GaussianBlur(65)
    )

    imagen = Image.alpha_composite(
        imagen,
        glow
    )

    draw = ImageDraw.Draw(imagen)

    draw.polygon(
        puntos,
        fill=(190, 20, 55, 255),
        outline=(255, 100, 120, 255)
    )

    return imagen


# ==========================================
# VISUAL: OCEANO
# ==========================================

def escena_oceano(t):

    imagen = crear_fondo(
        (0, 150, 210),
        (0, 20, 85)
    )

    draw = ImageDraw.Draw(imagen)

    for i in range(7):

        x = i * 200 - 100

        draw.polygon(
            [
                (x, 0),
                (x + 80, 0),
                (x + 210, 520),
                (x + 130, 520)
            ],
            fill=(80, 220, 255, 25)
        )

    for i in range(30):

        x = (i * 113) % WIDTH

        y = (
            HEIGHT
            - ((i * 83 + int(t * 55)) % HEIGHT)
        )

        radio = 4 + i % 7

        draw.ellipse(
            (
                x,
                y,
                x + radio * 2,
                y + radio * 2
            ),
            outline=(160, 235, 255, 200),
            width=2
        )

    for i in range(5):

        x = (
            i * 270
            + int(t * (35 + i * 5))
        ) % (WIDTH + 120) - 60

        y = 250 + i * 75

        draw.ellipse(
            (x - 45, y - 20, x + 45, y + 20),
            fill=(255, 175, 65, 255)
        )

        draw.polygon(
            [
                (x - 40, y),
                (x - 75, y - 25),
                (x - 75, y + 25)
            ],
            fill=(255, 135, 45, 255)
        )

        draw.ellipse(
            (x + 20, y - 7, x + 28, y + 1),
            fill=(10, 20, 35, 255)
        )

    draw.rectangle(
        (0, 650, WIDTH, HEIGHT),
        fill=(180, 145, 90, 255)
    )

    return imagen


# ==========================================
# VISUAL: NATURALEZA
# ==========================================

def escena_naturaleza(t):

    imagen = crear_fondo(
        (100, 190, 220),
        (30, 100, 65)
    )

    draw = ImageDraw.Draw(imagen)

    draw.ellipse(
        (950, 70, 1080, 200),
        fill=(255, 220, 100, 255)
    )

    for i in range(7):

        x = 80 + i * 190
        altura = 180 + (i % 3) * 60

        draw.rectangle(
            (x, 500 - altura, x + 35, 650),
            fill=(85, 55, 35, 255)
        )

        draw.ellipse(
            (
                x - 65,
                400 - altura,
                x + 100,
                540 - altura
            ),
            fill=(35, 120 + i * 8, 60, 255)
        )

    draw.rectangle(
        (0, 640, WIDTH, HEIGHT),
        fill=(45, 115, 50, 255)
    )

    return imagen


# ==========================================
# VISUAL: TECNOLOGIA
# ==========================================

def escena_tecnologia(t):

    imagen = crear_fondo(
        (5, 10, 35),
        (10, 45, 75)
    )

    draw = ImageDraw.Draw(imagen)

    pulso = int(10 * math.sin(t * 3))

    draw.rounded_rectangle(
        (430, 180, 850, 540),
        radius=35,
        fill=(15, 35, 65, 255),
        outline=(0, 220, 255, 255),
        width=5
    )

    draw.ellipse(
        (
            560 - pulso,
            280 - pulso,
            720 + pulso,
            440 + pulso
        ),
        fill=(0, 100, 180, 255),
        outline=(80, 240, 255, 255),
        width=5
    )

    for i in range(8):

        x = 470 + i * 45

        draw.line(
            (x, 180, x, 130),
            fill=(0, 220, 255, 180),
            width=3
        )

        draw.ellipse(
            (x - 5, 120, x + 5, 140),
            fill=(100, 240, 255, 255)
        )

    return imagen


# ==========================================
# VISUAL: HISTORIA
# ==========================================

def escena_historia(t):

    imagen = crear_fondo(
        (75, 45, 30),
        (25, 20, 30)
    )

    draw = ImageDraw.Draw(imagen)

    draw.rectangle(
        (260, 220, 1020, 610),
        fill=(135, 95, 55, 255),
        outline=(230, 180, 100, 255),
        width=5
    )

    for i in range(5):

        x = 320 + i * 140

        draw.rectangle(
            (x, 320, x + 65, 610),
            fill=(185, 135, 75, 255),
            outline=(240, 200, 130, 255),
            width=4
        )

    draw.polygon(
        [
            (220, 230),
            (640, 80),
            (1060, 230)
        ],
        fill=(175, 120, 65, 255)
    )

    draw.rectangle(
        (570, 440, 710, 610),
        fill=(55, 35, 25, 255)
    )

    return imagen


# ==========================================
# VISUAL GENERAL
# ==========================================

def escena_general(t):

    imagen = crear_fondo(
        (12, 20, 45),
        (20, 40, 75)
    )

    draw = ImageDraw.Draw(imagen)

    for i in range(8):

        radio = 50 + i * 35 + int(t * 12)

        draw.ellipse(
            (
                640 - radio,
                360 - radio,
                640 + radio,
                360 + radio
            ),
            outline=(0, 180, 220, 120),
            width=3
        )

    return imagen


# ==========================================
# ELEGIR VISUAL DE CADA ESCENA
# ==========================================

def obtener_visual(visual, categoria, t):

    biblioteca = {

        "presentacion": escena_general,
        "concepto": escena_general,
        "desarrollo": escena_general,

        "vista_espacial": escena_espacio,
        "estrellas": escena_estrellas,
        "planetas_galaxias": escena_planetas,
        "cierre_espacial": escena_espacio,

        "mundo_prehistorico": escena_dinosaurios,
        "dinosaurios": escena_dinosaurios,
        "habitat_prehistorico": escena_naturaleza,

        "superficie_oceanica": escena_oceano,
        "vida_marina": escena_oceano,
        "profundidades": escena_oceano,
        "cierre_oceanico": escena_oceano,

        "presentacion_anatomica": escena_corazon,
        "estructura_anatomica": escena_corazon,
        "funcion_anatomica": escena_corazon,
        "cierre_anatomico": escena_corazon,

        "presentacion_cientifica": escena_general,
        "observacion": escena_general,
        "proceso_cientifico": escena_tecnologia,
        "cierre_cientifico": escena_general,

        "paisaje_natural": escena_naturaleza,
        "biodiversidad": escena_naturaleza,
        "ecosistema": escena_naturaleza,
        "cierre_natural": escena_naturaleza,

        "presentacion_tecnologica": escena_tecnologia,
        "componentes": escena_tecnologia,
        "funcionamiento_tecnologico": escena_tecnologia,
        "cierre_tecnologico": escena_tecnologia,

        "epoca_historica": escena_historia,
        "origen_historico": escena_historia,
        "desarrollo_historico": escena_historia,
        "cierre_historico": escena_historia,

        "cierre": escena_general
    }

    funcion = biblioteca.get(
        visual,
        None
    )

    if funcion is None:

        if categoria == "universo":
            funcion = escena_espacio

        elif categoria == "dinosaurios":
            funcion = escena_dinosaurios

        elif categoria == "oceano":
            funcion = escena_oceano

        elif categoria == "anatomia":
            funcion = escena_corazon

        elif categoria == "naturaleza":
            funcion = escena_naturaleza

        elif categoria == "tecnologia":
            funcion = escena_tecnologia

        elif categoria == "historia":
            funcion = escena_historia

        else:
            funcion = escena_general

    return funcion(t)


# ==========================================
# APLICAR MOVIMIENTO
# ==========================================

def aplicar_movimiento(imagen, movimiento, t):

    if movimiento == "entrada_animada":

        desplazamiento = int(
            18 * abs(math.sin(t * 2))
        )

        capa = Image.new(
            "RGBA",
            (WIDTH, HEIGHT),
            (0, 0, 0, 0)
        )

        capa_draw = ImageDraw.Draw(capa)

        capa_draw.rectangle(
            (0, 0, WIDTH, desplazamiento),
            fill=(0, 0, 0, 15)
        )

        return Image.alpha_composite(
            imagen,
            capa
        )

    if movimiento == "aparicion_progresiva":

        brillo = int(
            8 * abs(math.sin(t * 2))
        )

        capa = Image.new(
            "RGBA",
            (WIDTH, HEIGHT),
            (0, 0, 0, brillo)
        )

        return Image.alpha_composite(
            imagen,
            capa
        )

    if movimiento == "movimiento_dinamico":

        desplazamiento = int(
            8 * math.sin(t * 2)
        )

        return imagen.transform(
            (WIDTH, HEIGHT),
            Image.Transform.AFFINE,
            (1, 0, desplazamiento, 0, 1, 0)
        )

    if movimiento == "transicion_final":

        oscurecer = int(
            12 * abs(math.sin(t))
        )

        capa = Image.new(
            "RGBA",
            (WIDTH, HEIGHT),
            (0, 0, 0, oscurecer)
        )

        return Image.alpha_composite(
            imagen,
            capa
        )

    return imagen


# ==========================================
# RENDERIZAR ESCENA
# ==========================================

def renderizar_escena(t, escena, categoria):

    visual = escena.get(
        "visual",
        "presentacion"
    )

    movimiento = escena.get(
        "movimiento",
        "entrada_animada"
    )

    imagen = obtener_visual(
        visual,
        categoria,
        t
    )

    imagen = aplicar_movimiento(
        imagen,
        movimiento,
        t
    )

    draw = ImageDraw.Draw(imagen)

    titulo = escena.get(
        "titulo",
        "ANIMAX STUDIO"
    )

    draw.rounded_rectangle(
        (35, 30, 900, 115),
        radius=18,
        fill=(0, 0, 0, 175)
    )

    draw.text(
        (55, 55),
        titulo[:65],
        fill=(255, 255, 255, 255),
        stroke_width=1
    )

    draw.rounded_rectangle(
        (35, HEIGHT - 75, 300, HEIGHT - 25),
        radius=12,
        fill=(0, 0, 0, 155)
    )

    draw.text(
        (50, HEIGHT - 60),
        "ANIMAX STUDIO",
        fill=(0, 230, 255, 255)
    )

    return np.array(
        imagen.convert("RGB")
    )


# ==========================================
# SELECCIONAR ESCENA SEGUN EL TIEMPO
# ==========================================

def obtener_escena_actual(t, escenas):

    tiempo_acumulado = 0

    for escena in escenas:

        limite = (
            tiempo_acumulado
            + escena["duracion"]
        )

        if t < limite:

            return escena, tiempo_acumulado

        tiempo_acumulado = limite

    return escenas[-1], tiempo_acumulado


# ==========================================
# GENERAR VIDEO
# ==========================================

def generar_video(tema, duracion):

    os.makedirs(
        "videos",
        exist_ok=True
    )

    plan = crear_plan(
        tema,
        duracion
    )

    mostrar_plan(plan)

    escenas = plan["escenas"]
    categoria = plan["categoria"]

    def generar_fotograma(t):

        escena, inicio = obtener_escena_actual(
            t,
            escenas
        )

        tiempo_local = t - inicio

        return renderizar_escena(
            tiempo_local,
            escena,
            categoria
        )

    clip = VideoClip(
        generar_fotograma,
        duration=duracion
    )

    salida = "videos/ANIMAX_2D_FINAL.mp4"

    try:

        clip.write_videofile(
            salida,
            fps=FPS,
            codec="libx264",
            audio=False
        )

    finally:

        clip.close()

    print("================================")
    print("ANIMAX STUDIO")
    print("GENERACION COMPLETADA")
    print("Version:", VERSION)
    print("Tema:", tema)
    print("Escenas:", len(escenas))
    print("Archivo:", salida)
    print("================================")


# ==========================================
# INICIO
# ==========================================

if __name__ == "__main__":

    tema, duracion = obtener_configuracion()

    print("ANIMAX STUDIO")
    print("Version:", VERSION)
    print("Tema:", tema)
    print("Duracion:", duracion)

    generar_video(
        tema,
        duracion
    )
