
import os
import math
import numpy as np

from PIL import Image, ImageDraw, ImageFilter
from moviepy import VideoClip

from planificador_escenas import (
    crear_plan,
    mostrar_plan,
    validar_tipo_produccion
)

# ==========================================
# ANIMAX STUDIO - GENERADOR 2D
# VERSION 5.1
# ==========================================

VERSION = "5.1"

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

    tipo_produccion = os.environ.get(
        "ANIMAX_TIPO_PRODUCCION",
        "animacion_2d"
    ).strip().lower()

    if not tema:
        raise ValueError("Debes indicar un tema.")

    if not 5 <= duracion <= 60:
        raise ValueError("Duracion no valida.")

    tipo_produccion = validar_tipo_produccion(
        tipo_produccion
    )

    if tipo_produccion != "animacion_2d":
        raise ValueError(
            "Este generador actualmente solo produce animaciones 2D. "
            "Los otros motores siguen en desarrollo."
        )

    return tema, duracion, tipo_produccion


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
# UTILIDAD: BRILLO
# ==========================================

def agregar_brillo(imagen, caja, color, desenfoque=45):

    capa = Image.new(
        "RGBA",
        (WIDTH, HEIGHT),
        (0, 0, 0, 0)
    )

    draw = ImageDraw.Draw(capa)

    draw.ellipse(
        caja,
        fill=color
    )

    capa = capa.filter(
        ImageFilter.GaussianBlur(desenfoque)
    )

    return Image.alpha_composite(
        imagen,
        capa
    )


# ==========================================
# VISUAL: ESPACIO
# ==========================================

def escena_espacio(t):

    imagen = crear_fondo(
        (3, 5, 25),
        (12, 10, 55)
    )

    draw = ImageDraw.Draw(imagen)

    for i in range(150):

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

    radio = 115 + int(
        5 * math.sin(t * 2)
    )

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
# VISUAL: SISTEMA SOLAR
# ==========================================

def escena_sistema_solar(t):

    imagen = escena_espacio(t)

    draw = ImageDraw.Draw(imagen)

    centro_x = 640
    centro_y = 355

    draw.ellipse(
        (centro_x - 65, centro_y - 65,
         centro_x + 65, centro_y + 65),
        fill=(255, 175, 35, 255),
        outline=(255, 235, 130, 255),
        width=5
    )

    draw.ellipse(
        (centro_x - 95, centro_y - 95,
         centro_x + 95, centro_y + 95),
        outline=(255, 170, 50, 70),
        width=8
    )

    planetas = [
        (115, 115, (150, 140, 125)),
        (165, 150, (220, 175, 90)),
        (220, 190, (60, 135, 230)),
        (280, 230, (190, 85, 55)),
        (350, 285, (210, 175, 125)),
    ]

    for i, (rx, ry, color) in enumerate(planetas):

        angulo = t * (0.45 / (i + 1)) + i

        x = centro_x + int(rx * math.cos(angulo))
        y = centro_y + int(ry * math.sin(angulo))

        draw.ellipse(
            (
                centro_x - rx,
                centro_y - ry,
                centro_x + rx,
                centro_y + ry
            ),
            outline=(100, 160, 220, 100),
            width=2
        )

        radio = 10 + i * 4

        draw.ellipse(
            (
                x - radio,
                y - radio,
                x + radio,
                y + radio
            ),
            fill=color,
            outline=(230, 230, 255, 180),
            width=2
        )

    return imagen


# ==========================================
# VISUAL: ESTRELLAS
# ==========================================

def escena_estrellas(t):

    imagen = crear_fondo(
        (5, 5, 35),
        (35, 10, 75)
    )

    draw = ImageDraw.Draw(imagen)

    for i in range(65):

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

    imagen = agregar_brillo(
        imagen,
        (
            centro[0] - 140,
            centro[1] - 140,
            centro[0] + 140,
            centro[1] + 140
        ),
        (255, 130, 30, 100),
        60
    )

    draw = ImageDraw.Draw(imagen)

    draw.ellipse(
        (
            centro[0] - 85,
            centro[1] - 85,
            centro[0] + 85,
            centro[1] + 85
        ),
        fill=(255, 150, 50, 255),
        outline=(255, 230, 140, 255),
        width=5
    )

    return imagen


# ==========================================
# VISUAL: GALAXIA
# ==========================================

def escena_galaxia(t):

    imagen = escena_espacio(t)

    centro_x = 640
    centro_y = 350

    capa = Image.new(
        "RGBA",
        (WIDTH, HEIGHT),
        (0, 0, 0, 0)
    )

    draw = ImageDraw.Draw(capa)

    for i in range(180):

        angulo = i * 2.4 + t * 0.25
        radio = 25 + (i % 60) * 4

        x = centro_x + math.cos(angulo) * radio
        y = centro_y + math.sin(angulo) * radio * 0.48

        tamano = 2 + i % 4

        draw.ellipse(
            (
                x - tamano,
                y - tamano,
                x + tamano,
                y + tamano
            ),
            fill=(150, 180, 255, 220)
        )

    capa = capa.filter(
        ImageFilter.GaussianBlur(0.5)
    )

    imagen = Image.alpha_composite(
        imagen,
        capa
    )

    imagen = agregar_brillo(
        imagen,
        (590, 300, 690, 400),
        (180, 150, 255, 100),
        45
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

    movimiento = int(
        12 * math.sin(t * 3)
    )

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

    paso = int(
        10 * math.sin(t * 5)
    )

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

    imagen = agregar_brillo(
        imagen,
        (390, 160, 890, 600),
        (255, 0, 50, 90),
        65
    )

    draw = ImageDraw.Draw(imagen)

    draw.polygon(
        puntos,
        fill=(190, 20, 55, 255),
        outline=(255, 100, 120, 255)
    )

    return imagen


# ==========================================
# VISUAL: CEREBRO
# ==========================================

def escena_cerebro(t):

    imagen = crear_fondo(
        (18, 12, 35),
        (65, 25, 65)
    )

    pulso = 5 * math.sin(t * 2)

    imagen = agregar_brillo(
        imagen,
        (390, 160, 890, 600),
        (225, 125, 155, 85),
        65
    )

    draw = ImageDraw.Draw(imagen)

    # Silueta principal

    draw.ellipse(
        (
            420,
            205 + pulso,
            860,
            570 + pulso
        ),
        fill=(205, 145, 155, 255),
        outline=(255, 205, 210, 255),
        width=6
    )

    # Hemisferios

    draw.ellipse(
        (
            440,
            220 + pulso,
            645,
            550 + pulso
        ),
        fill=(220, 160, 170, 255),
        outline=(255, 215, 220, 255),
        width=3
    )

    draw.ellipse(
        (
            635,
            220 + pulso,
            840,
            550 + pulso
        ),
        fill=(190, 130, 150, 255),
        outline=(245, 200, 210, 255),
        width=3
    )

    # Surcos cerebrales

    for i in range(6):

        x = 465 + i * 30

        draw.arc(
            (
                x,
                245 + pulso,
                x + 85,
                420 + pulso
            ),
            30,
            300,
            fill=(125, 70, 100, 255),
            width=5
        )

        x2 = 650 + i * 25

        draw.arc(
            (
                x2,
                245 + pulso,
                x2 + 85,
                420 + pulso
            ),
            30,
            300,
            fill=(125, 70, 100, 255),
            width=5
        )

    # Cerebelo

    draw.ellipse(
        (680, 480, 820, 590),
        fill=(175, 115, 135, 255),
        outline=(235, 190, 200, 255),
        width=4
    )

    # Tronco encefalico

    draw.rounded_rectangle(
        (610, 490, 680, 625),
        radius=25,
        fill=(190, 130, 145, 255),
        outline=(240, 195, 200, 255),
        width=4
    )

    return imagen


# ==========================================
# VISUAL: PULMONES
# ==========================================

def escena_pulmones(t):

    imagen = crear_fondo(
        (10, 20, 40),
        (30, 55, 90)
    )

    draw = ImageDraw.Draw(imagen)

    respiracion = 1 + 0.035 * math.sin(t * 2)

    draw.rounded_rectangle(
        (615, 125, 665, 365),
        radius=18,
        fill=(190, 210, 220, 255),
        outline=(235, 245, 255, 255),
        width=4
    )

    draw.line(
        (640, 330, 500, 430),
        fill=(190, 210, 220, 255),
        width=24
    )

    draw.line(
        (640, 330, 780, 430),
        fill=(190, 210, 220, 255),
        width=24
    )

    draw.ellipse(
        (
            340 - int(20 * respiracion),
            300,
            630 + int(20 * respiracion),
            640
        ),
        fill=(185, 80, 120, 255),
        outline=(255, 165, 190, 255),
        width=5
    )

    draw.ellipse(
        (
            650 - int(20 * respiracion),
            300,
            940 + int(20 * respiracion),
            640
        ),
        fill=(185, 80, 120, 255),
        outline=(255, 165, 190, 255),
        width=5
    )

    draw.line(
        (640, 365, 640, 560),
        fill=(220, 220, 230, 255),
        width=15
    )

    return imagen


# ==========================================
# VISUAL: CUERPO HUMANO
# ==========================================

def escena_cuerpo_humano(t):

    imagen = crear_fondo(
        (10, 20, 40),
        (35, 40, 75)
    )

    draw = ImageDraw.Draw(imagen)

    draw.ellipse(
        (555, 90, 725, 260),
        fill=(205, 165, 135, 255),
        outline=(255, 220, 190, 255),
        width=5
    )

    draw.rounded_rectangle(
        (500, 245, 780, 590),
        radius=85,
        fill=(65, 125, 190, 255),
        outline=(160, 220, 255, 255),
        width=5
    )

    draw.line(
        (515, 290, 365, 510),
        fill=(205, 165, 135, 255),
        width=55
    )

    draw.line(
        (765, 290, 915, 510),
        fill=(205, 165, 135, 255),
        width=55
    )

    draw.line(
        (585, 565, 555, 690),
        fill=(205, 165, 135, 255),
        width=65
    )

    draw.line(
        (695, 565, 725, 690),
        fill=(205, 165, 135, 255),
        width=65
    )

    draw.ellipse(
        (605, 300, 675, 370),
        fill=(200, 40, 65, 255)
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

    pulso = int(
        10 * math.sin(t * 3)
    )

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
# VISUAL: HISTORIA Y CIVILIZACIONES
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
# VISUAL: PIRAMIDES EGIPCIAS
# ==========================================

def escena_egipto(t):

    imagen = crear_fondo(
        (210, 135, 65),
        (90, 55, 35)
    )

    draw = ImageDraw.Draw(imagen)

    draw.ellipse(
        (950, 70, 1080, 200),
        fill=(255, 220, 130, 255)
    )

    draw.polygon(
        [
            (180, 580),
            (440, 230),
            (700, 580)
        ],
        fill=(210, 165, 95, 255),
        outline=(255, 220, 160, 255)
    )

    draw.polygon(
        [
            (600, 580),
            (850, 310),
            (1100, 580)
        ],
        fill=(180, 135, 75, 255),
        outline=(240, 195, 125, 255)
    )

    draw.rectangle(
        (0, 580, WIDTH, HEIGHT),
        fill=(165, 115, 65, 255)
    )

    return imagen


# ==========================================
# VISUAL: CIVILIZACION MAYA
# ==========================================

def escena_maya(t):

    imagen = crear_fondo(
        (45, 105, 95),
        (15, 45, 50)
    )

    draw = ImageDraw.Draw(imagen)

    draw.rectangle(
        (330, 450, 950, 630),
        fill=(105, 135, 90, 255)
    )

    for nivel in range(4):

        ancho = 500 - nivel * 100
        x = 640 - ancho // 2
        y = 450 - nivel * 75

        draw.rectangle(
            (x, y, x + ancho, y + 75),
            fill=(125, 150, 100, 255),
            outline=(205, 195, 130, 255),
            width=3
        )

    draw.rectangle(
        (590, 370, 690, 450),
        fill=(50, 75, 65, 255)
    )

    draw.rectangle(
        (0, 630, WIDTH, HEIGHT),
        fill=(35, 90, 55, 255)
    )

    return imagen


# ==========================================
# VISUAL: DINOSAURIO Y HABITAT
# ==========================================

def escena_habitat(t):

    imagen = crear_fondo(
        (110, 185, 210),
        (80, 135, 75)
    )

    draw = ImageDraw.Draw(imagen)

    draw.ellipse(
        (920, 70, 1060, 210),
        fill=(255, 215, 105, 255)
    )

    draw.polygon(
        [
            (0, 450),
            (220, 250),
            (460, 470),
            (700, 220),
            (950, 460),
            (1280, 280),
            (1280, 720),
            (0, 720)
        ],
        fill=(70, 120, 75, 255)
    )

    draw.rectangle(
        (0, 520, WIDTH, HEIGHT),
        fill=(50, 105, 55, 255)
    )

    for i in range(8):

        x = i * 175 + 20

        draw.rectangle(
            (x, 400, x + 25, 600),
            fill=(75, 55, 35, 255)
        )

        draw.ellipse(
            (x - 60, 340, x + 85, 460),
            fill=(30, 105, 50, 255)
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
# BIBLIOTECA DE VISUALES
# ==========================================

def obtener_visual(visual, categoria, t):

    biblioteca = {

        # Anatomia

        "corazon": escena_corazon,
        "cerebro": escena_cerebro,
        "pulmones": escena_pulmones,
        "cuerpo_humano": escena_cuerpo_humano,

        # Universo

        "espacio": escena_espacio,
        "planetas": escena_sistema_solar,
        "estrellas": escena_estrellas,
        "galaxias": escena_galaxia,

        # Dinosaurios

        "dinosaurio": escena_dinosaurios,
        "habitat": escena_habitat,

        # Historia

        "historia": escena_historia,
        "egipto": escena_egipto,
        "maya": escena_maya,

        # Otros

        "oceano": escena_oceano,
        "naturaleza": escena_naturaleza,
        "tecnologia": escena_tecnologia,

        # Generales

        "observacion": escena_general,
        "proceso": escena_tecnologia,
        "cierre": escena_general

    }

    funcion = biblioteca.get(
        visual
    )

    if funcion is None:

        if categoria == "universo":
            funcion = escena_espacio

        elif categoria == "dinosaurios":
            funcion = escena_dinosaurios

        elif categoria == "oceano":
            funcion = escena_oceano

        elif categoria == "anatomia":
            funcion = escena_cuerpo_humano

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
# MOVIMIENTOS DE CAMARA
# ==========================================

def aplicar_movimiento(imagen, movimiento, t):

    if movimiento in (
        "acercamiento",
        "desplazamiento",
        "movimiento",
        "orbita",
        "rotacion",
        "alejamiento",
        "pulso"
    ):

        desplazamiento_x = 0
        desplazamiento_y = 0

        if movimiento == "acercamiento":

            desplazamiento_x = int(
                8 * math.sin(t * 1.5)
            )

        elif movimiento == "desplazamiento":

            desplazamiento_x = int(
                12 * math.sin(t * 1.2)
            )

        elif movimiento == "movimiento":

            desplazamiento_y = int(
                8 * math.sin(t * 2)
            )

        elif movimiento == "orbita":

            desplazamiento_x = int(
                10 * math.cos(t * 1.5)
            )

            desplazamiento_y = int(
                7 * math.sin(t * 1.5)
            )

        elif movimiento == "rotacion":

            desplazamiento_x = int(
                6 * math.sin(t * 2)
            )

        elif movimiento == "alejamiento":

            desplazamiento_y = int(
                5 * math.cos(t)
            )

        elif movimiento == "pulso":

            desplazamiento_y = int(
                5 * math.sin(t * 3)
            )

        return imagen.transform(
            (WIDTH, HEIGHT),
            Image.Transform.AFFINE,
            (
                1, 0, desplazamiento_x,
                0, 1, desplazamiento_y
            )
        )

    return imagen


# ==========================================
# RENDERIZAR ESCENA
# ==========================================

def renderizar_escena(t, escena, categoria):

    visual = escena.get(
        "visual",
        "observacion"
    )

    movimiento = escena.get(
        "movimiento",
        "acercamiento"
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

    # Titulo

    draw.rounded_rectangle(
        (35, 30, 1000, 115),
        radius=18,
        fill=(0, 0, 0, 190)
    )

    draw.text(
        (55, 55),
        titulo[:65],
        fill=(255, 255, 255, 255),
        stroke_width=1
    )

    # Marca

    draw.rounded_rectangle(
        (35, HEIGHT - 75, 300, HEIGHT - 25),
        radius=12,
        fill=(0, 0, 0, 175)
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

def generar_video(tema, duracion, tipo_produccion):

    os.makedirs(
        "videos",
        exist_ok=True
    )

    plan = crear_plan(
        tema,
        duracion,
        tipo_produccion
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
    print("Tipo:", tipo_produccion)
    print("Categoria:", categoria)
    print("Escenas:", len(escenas))
    print("Archivo:", salida)
    print("================================")


# ==========================================
# INICIO
# ==========================================

if __name__ == "__main__":

    tema, duracion, tipo_produccion = obtener_configuracion()

    print("ANIMAX STUDIO")
    print("Version:", VERSION)
    print("Tema:", tema)
    print("Duracion:", duracion)
    print("Tipo:", tipo_produccion)

    generar_video(
        tema,
        duracion,
        tipo_produccion
    )
