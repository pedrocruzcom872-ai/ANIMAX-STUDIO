
import os
import subprocess

# ==========================================
# ANIMAX STUDIO - ENSAMBLADOR DE VIDEO
# Version 1.0
# ==========================================

CARPETA = "videos"

VIDEO = os.path.join(
    CARPETA,
    "ANIMAX_cerebro_preview.mp4"
)

AUDIO = os.path.join(
    CARPETA,
    "ANIMAX_cerebro_narracion.mp3"
)

MUSICA = os.path.join(
    CARPETA,
    "ANIMAX_musica_documental.wav"
)

SUBTITULOS = os.path.join(
    CARPETA,
    "ANIMAX_cerebro_subtitulos.srt"
)

SALIDA = os.path.join(
    CARPETA,
    "ANIMAX_WORLD_CEREBRO_FINAL.mp4"
)

def comprobar_archivos():

    archivos = [
        VIDEO,
        AUDIO,
        MUSICA,
        SUBTITULOS
    ]

    for archivo in archivos:

        if not os.path.exists(archivo):
            raise FileNotFoundError(
                "Falta el archivo: " + archivo
            )

def ensamblar():

    comprobar_archivos()

    comando = [
        "ffmpeg",
        "-y",

        "-i", VIDEO,
        "-i", AUDIO,
        "-i", MUSICA,

        "-filter_complex",
        "[1:a]volume=1.0[voz];"
        "[2:a]volume=0.12[musica];"
        "[voz][musica]amix=inputs=2:duration=first:dropout_transition=2[audio]",

        "-map", "0:v:0",
        "-map", "[audio]",

        "-vf",
        "subtitles=" + SUBTITULOS.replace("\\", "/"),

        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "20",

        "-c:a", "aac",
        "-b:a", "192k",

        "-pix_fmt", "yuv420p",
        "-shortest",

        SALIDA
    ]

    print("================================")
    print("ANIMAX STUDIO")
    print("ENSAMBLANDO VIDEO FINAL")
    print("================================")

    subprocess.run(
        comando,
        check=True
    )

    print("VIDEO FINAL GENERADO:")
    print(SALIDA)

if __name__ == "__main__":
    ensamblar()
