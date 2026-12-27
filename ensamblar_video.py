
import os
import subprocess

# ==========================================
# ANIMAX STUDIO - ENSAMBLADOR CENTRAL
# Version 1.2
# ==========================================

CARPETA = "videos"

VIDEO = os.path.join(
    CARPETA, "ANIMAX_cerebro_preview.mp4"
)

AUDIO = os.path.join(
    CARPETA, "ANIMAX_cerebro_narracion.mp3"
)

MUSICA = os.path.join(
    CARPETA, "ANIMAX_musica_documental.wav"
)

SUBTITULOS = os.path.join(
    CARPETA, "ANIMAX_cerebro_subtitulos.srt"
)

SALIDA = os.path.join(
    CARPETA, "ANIMAX_WORLD_CEREBRO_FINAL.mp4"
)

DURACION = 60

def comprobar_archivos():

    archivos = [
        VIDEO,
        AUDIO,
        MUSICA,
        SUBTITULOS
    ]

    for archivo in archivos:

        if not os.path.isfile(archivo):
            raise FileNotFoundError(
                "Falta el archivo: " + archivo
            )

        if os.path.getsize(archivo) == 0:
            raise RuntimeError(
                "El archivo esta vacio: " + archivo
            )

def ensamblar():

    comprobar_archivos()

    filtro = (
        "[1:a]volume=1.0[voz];"
        "[2:a]volume=0.12,"
        "afade=t=out:st=55:d=5[musica];"
        "[voz][musica]"
        "amix=inputs=2:duration=longest:"
        "dropout_transition=2,"
        "atrim=duration=60,"
        "afade=t=out:st=58:d=2[audio]"
    )

    comando = [
        "ffmpeg",
        "-y",

        "-i", VIDEO,
        "-i", AUDIO,
        "-i", MUSICA,

        "-filter_complex", filtro,

        "-map", "0:v:0",
        "-map", "[audio]",

        "-vf",
        "subtitles=" + SUBTITULOS.replace("\\", "/"),

        "-t", str(DURACION),

        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "20",

        "-c:a", "aac",
        "-b:a", "192k",

        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",

        SALIDA
    ]

    print("================================")
    print("ANIMAX STUDIO")
    print("ENSAMBLADOR CENTRAL 1.2")
    print("================================")

    subprocess.run(
        comando,
        check=True
    )

    if not os.path.isfile(SALIDA):
        raise RuntimeError(
            "No se encontro el video final."
        )

    if os.path.getsize(SALIDA) == 0:
        raise RuntimeError(
            "El video final esta vacio."
        )

    print("PRODUCCION COMPLETADA")
    print("VIDEO FINAL:", SALIDA)

if __name__ == "__main__":
    ensamblar()
