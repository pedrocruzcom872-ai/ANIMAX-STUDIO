import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from moviepy import VideoClip

# ==========================================
# ANIMAX STUDIO - GENERADOR 2D
# VERSION 2.0
# ==========================================

VERSION = "2.0"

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
        raise ValueError(
            "La duracion debe estar entre 5 y 60 segundos."
        )

    return tema, duracion


# ==========================================
# IDENTIFICAR TEMA
# ==========================================

def identificar_tema(tema):

    texto = tema.lower()

    if any(p in texto for p in [
        "universo", "espacio", "planeta",
        "galaxia", "estrella", "astronomia"
    ]):
        return "universo"

    if any(p in texto for p in [
        "dinosaurio", "dinosaurios",
        "prehistoria", "jurassico"
    ]):
        return "dinosaurios"

    if any(p in texto for p in [
        "corazon", "corazón", "anatomia",
        "anatomía", "sistema circulatorio"
    ]):
        return "corazon"

    if any(p in texto for p in [
        "oceano", "océano", "mar",
        "submarino", "peces", "agua"
    ]):
        return "oceano"

    return "general"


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
# UNIVERSO
# ==========================================

def escena_universo(t):

    imagen = crear_fondo(
        (3, 5, 25),
        (12, 10, 55)
    )

    draw = ImageDraw.Draw(imagen)

    # Estrellas
    for i in range(100):

        x = (i * 173 + 37) % WIDTH
        y = (i * 97 + 19) % HEIGHT

        brillo = int(
            130 + 100 * abs(math.sin(t * 2 + i))
        )

        draw.ellipse(
            (x, y, x + 3, y + 3),
            fill=(brillo, brillo, 255, 255)
        )

    # Planeta central
    centro_x = 640
    centro_y = 365

    pulso = 1 + 0.025 * math.sin(t * 2)

    radio = int(105 * pulso)

    draw.ellipse(
        (
            centro_x - radio,
            centro_y - radio,
            centro_x + radio,
            centro_y + radio
        ),
        fill=(40, 90, 190, 255),
        outline=(120, 190, 255, 255),
        width=5
    )

    # Superficie del planeta
    draw.ellipse(
        (centro_x - 55, centro_y - 45,
         centro_x + 10, centro_y + 15),
        fill=(65, 150, 210, 255)
    )

    draw.ellipse(
        (centro_x + 15, centro_y + 25,
         centro_x + 55, centro_y + 55),
        fill=(30, 65, 145, 255)
    )

    # Orbita
    orbita = Image.new(
        "RGBA",
        (WIDTH, HEIGHT),
        (0, 0, 0, 0)
    )

    od = ImageDraw.Draw(orbita)

    od.ellipse(
        (420, 290, 860, 440),
        outline=(100, 190, 255, 200),
        width=3
    )

    imagen = Image.alpha_composite(
        imagen,
        orbita
    )

    return imagen


# ==========================================
# DINOSAURIOS
# ==========================================

def escena_dinosaurios(t):

    imagen = crear_fondo(
        (100, 175, 220),
        (210, 190, 120)
    )

    draw = ImageDraw.Draw(imagen)

    # Sol
    draw.ellipse(
        (930, 80, 1070, 220),
        fill=(255, 205, 90, 255)
    )

    # Montañas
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

    # Suelo
    draw.rectangle(
        (0, 510, WIDTH, HEIGHT),
        fill=(65, 105, 55, 255)
    )

    # Dinosaurio estilizado
    movimiento = int(12 * math.sin(t * 3))

    cuerpo_y = 410 + movimiento

    # Cola
    draw.polygon(
        [
            (460, cuerpo_y),
            (290, cuerpo_y - 45),
            (345, cuerpo_y + 35)
        ],
        fill=(45, 105, 65, 255)
    )

    # Cuerpo
    draw.ellipse(
        (380, cuerpo_y - 100,
         770, cuerpo_y + 100),
        fill=(55, 135, 75, 255)
    )

    # Cuello
    draw.polygon(
        [
            (670, cuerpo_y - 70),
            (750, cuerpo_y - 180),
            (820, cuerpo_y - 160),
            (760, cuerpo_y + 5)
        ],
        fill=(55, 135, 75, 255)
    )

    # Cabeza
    draw.ellipse(
        (745, cuerpo_y - 225,
         900, cuerpo_y - 130),
        fill=(65, 150, 85, 255)
    )

    # Ojo
    draw.ellipse(
        (850, cuerpo_y - 200,
         870, cuerpo_y - 180),
        fill=(15, 20, 15, 255)
    )

    # Patas
    paso = int(10 * math.sin(t * 5))

    draw.rectangle(
        (440, cuerpo_y + 60,
         500, cuerpo_y + 180 + paso),
        fill=(45, 105, 60, 255)
    )

    draw.rectangle(
        (650, cuerpo_y + 60,
         710, cuerpo_y + 180 - paso),
        fill=(45, 105, 60, 255)
    )

    return imagen


# ==========================================
# CORAZON HUMANO ESTILIZADO
# ==========================================

def escena_corazon(t):

    imagen = crear_fondo(
        (25, 5, 20),
        (65, 5, 30)
    )

    draw = ImageDraw.Draw(imagen)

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

    # Resplandor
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
# OCEANO
# ==========================================

def escena_oceano(t):

    imagen = crear_fondo(
        (0, 150, 210),
        (0, 20, 85)
    )

    draw = ImageDraw.Draw(imagen)

    # Rayos de luz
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

    # Burbujas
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

    # Peces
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

    # Arena
    draw.rectangle(
        (0, 650, WIDTH, HEIGHT),
        fill=(180, 145, 90, 255)
    )

    return imagen


# ==========================================
# ESCENA GENERAL
# ==========================================

def escena_general(t):

    imagen = crear_fondo(
        (12, 20, 45),
        (20, 40, 75)
    )

    draw = ImageDraw.Draw(imagen)

    # Ondas animadas
    for i in range(8):

        radio = 50 + i * 35 + int(t * 12)

        draw.ellipse(
            (
                640 - radio,
                360 - radio,
                640 + radio,
                360 + radio
            ),
            outline=(0, 180, 220, 90),
            width=3
        )

    return imagen


# ==========================================
# CREAR ESCENA
# ==========================================

def crear_escena(t, tema):

    tipo = identificar_tema(tema)

    if tipo == "universo":
        imagen = escena_universo(t)

    elif tipo == "dinosaurios":
        imagen = escena_dinosaurios(t)

    elif tipo == "corazon":
        imagen = escena_corazon(t)

    elif tipo == "oceano":
        imagen = escena_oceano(t)

    else:
        imagen = escena_general(t)

    draw = ImageDraw.Draw(imagen)

    # Titulo
    titulo = tema[:55]

    draw.text(
        (45, 40),
        titulo,
        fill=(255, 255, 255, 255),
        stroke_width=1
    )

    # Marca
    draw.text(
        (45, HEIGHT - 55),
        "ANIMAX STUDIO",
        fill=(0, 230, 255, 255)
    )

    return np.array(
        imagen.convert("RGB")
    )


# ==========================================
# GENERAR VIDEO
# ==========================================

def generar_video(tema, duracion):

    os.makedirs("videos", exist_ok=True)

    clip = VideoClip(
        lambda t: crear_escena(t, tema),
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
    print("Tema:", tema)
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
    print("Tipo:", identificar_tema(tema))
    print("Duracion:", duracion)

    generar_video(tema, duracion)

