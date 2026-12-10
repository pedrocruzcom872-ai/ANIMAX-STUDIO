
import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from moviepy import VideoClip

WIDTH = 1920
HEIGHT = 1080
FPS = 24

def crear_escena(t):
    imagen = Image.new("RGB", (WIDTH, HEIGHT), (3, 7, 18))
    draw = ImageDraw.Draw(imagen)

    # Fondo cinematográfico
    for y in range(HEIGHT):
        intensidad = int(8 + 12 * (y / HEIGHT))
        draw.line((0, y, WIDTH, y),
                  fill=(3, intensidad, intensidad + 15))

    centro_x = WIDTH // 2
    centro_y = HEIGHT // 2

    # Pulso animado
    pulso = 1 + 0.07 * math.sin(t * 2 * math.pi * 1.3)

    radio = int(180 * pulso)

    # Resplandor
    glow = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)

    gd.ellipse(
        (centro_x-radio*2, centro_y-radio*2,
         centro_x+radio*2, centro_y+radio*2),
        fill=(0, 120, 255, 35)
    )

    glow = glow.filter(ImageFilter.GaussianBlur(100))
    imagen = Image.alpha_composite(
        imagen.convert("RGBA"), glow
    )

    # Corazón estilizado
    draw = ImageDraw.Draw(imagen)

    puntos = []

    for i in range(300):
        a = 2 * math.pi * i / 300

        x = 16 * math.sin(a)**3
        y = (13 * math.cos(a)
             - 5 * math.cos(2*a)
             - 2 * math.cos(3*a)
             - math.cos(4*a))

        px = centro_x + x * 15 * pulso
        py = centro_y - y * 15 * pulso

        puntos.append((px, py))

    draw.polygon(
        puntos,
        fill=(220, 25, 65, 255),
        outline=(255, 100, 130, 255)
    )

    # Título
    draw.text(
        (centro_x - 160, 130),
        "EL CORAZÓN HUMANO",
        fill=(255, 255, 255, 255),
        stroke_width=1
    )

    draw.text(
        (centro_x - 140, 850),
        "ANIMAX STUDIO",
        fill=(0, 220, 255, 255)
    )

    return np.array(imagen.convert("RGB"))

def generar_video(duracion):
    os.makedirs("videos", exist_ok=True)

    clip = VideoClip(
        crear_escena,
        duration=duracion
    )

    clip.write_videofile(
        "videos/animax_corazon.mp4",
        fps=FPS,
        codec="libx264",
        audio=False
    )

    clip.close()

if __name__ == "__main__":
    duracion = int(os.environ.get("DURACION", "5"))

    if duracion not in (5, 10):
        raise ValueError("Duración no válida")

    generar_video(duracion)
