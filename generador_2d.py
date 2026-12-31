
import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from moviepy import VideoClip

# =====================================
# ANIMAX STUDIO - GENERADOR 2D
# =====================================

VERSION = "1.0"

WIDTH = 1280
HEIGHT = 720
FPS = 24


def obtener_configuracion():
    tema = os.environ.get(
        "ANIMAX_TEMA",
        "El universo"
    )

    duracion = int(
        os.environ.get("ANIMAX_DURACION", "10")
    )

    if not tema.strip():
        raise ValueError("Debes indicar un tema.")

    if duracion < 5 or duracion > 60:
        raise ValueError(
            "La duración debe estar entre 5 y 60 segundos."
        )

    return tema.strip(), duracion


def crear_fondo(t):
    imagen = Image.new(
        "RGB",
        (WIDTH, HEIGHT),
        (5, 10, 25)
    )

    draw = ImageDraw.Draw(imagen)

    for y in range(HEIGHT):
        intensidad = int(8 + 15 * y / HEIGHT)

        draw.line(
            (0, y, WIDTH, y),
            fill=(3, intensidad, intensidad + 20)
        )

    return imagen


def crear_escena(t, tema):
    imagen = crear_fondo(t)

    centro_x = WIDTH // 2
    centro_y = HEIGHT // 2

    # Resplandor animado
    pulso = 1 + 0.08 * math.sin(t * 2)

    glow = Image.new(
        "RGBA",
        (WIDTH, HEIGHT),
        (0, 0, 0, 0)
    )

    gd = ImageDraw.Draw(glow)

    radio = int(130 * pulso)

    gd.ellipse(
        (
            centro_x - radio * 2,
            centro_y - radio * 2,
            centro_x + radio * 2,
            centro_y + radio * 2
        ),
        fill=(0, 160, 255, 35)
    )

    glow = glow.filter(
        ImageFilter.GaussianBlur(70)
    )

    imagen = Image.alpha_composite(
        imagen.convert("RGBA"),
        glow
    )

    draw = ImageDraw.Draw(imagen)

    # Partículas animadas
    for i in range(35):
        x = (i * 173 + int(t * 35)) % WIDTH
        y = (i * 97) % HEIGHT

        draw.ellipse(
            (x, y, x + 4, y + 4),
            fill=(0, 220, 255, 180)
        )

    # Elemento visual central de la plantilla
    radio_central = int(85 * pulso)

    draw.ellipse(
        (
            centro_x - radio_central,
            centro_y - radio_central,
            centro_x + radio_central,
            centro_y + radio_central
        ),
        fill=(0, 95, 150, 255),
        outline=(0, 225, 255, 255),
        width=5
    )

    # Título del tema
    titulo = tema[:55]

    draw.text(
        (55, 55),
        titulo,
        fill=(255, 255, 255, 255),
        stroke_width=1
    )

    draw.text(
        (55, HEIGHT - 65),
        "ANIMAX STUDIO",
        fill=(0, 220, 255, 255)
    )

    return np.array(imagen.convert("RGB"))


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

    print("ANIMAX 2D: video generado.")
    print("Archivo:", salida)


if __name__ == "__main__":
    tema, duracion = obtener_configuracion()

    print("ANIMAX STUDIO")
    print("Versión:", VERSION)
    print("Tema:", tema)
    print("Duración:", duracion)

    generar_video(tema, duracion)
