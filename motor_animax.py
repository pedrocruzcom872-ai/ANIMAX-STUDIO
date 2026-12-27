import os
import sys
import shutil
import subprocess
import glob

VERSION = "1.4"

def mostrar_menu():
    print("================================")
    print("       ANIMAX STUDIO")
    print("       MOTOR CENTRAL")
    print("================================")
    print("Version:", VERSION)

def ejecutar_blender(archivo, argumentos=None):
    blender = shutil.which("blender")

    if not blender:
        raise RuntimeError("Blender no esta instalado.")

    comando = [
        blender,
        "-b",
        "-t", "2",
        "--python-exit-code", "1",
        "-P", archivo
    ]

    if argumentos:
        comando += ["--"] + argumentos

    subprocess.run(comando, check=True)

def ejecutar_python(archivo):
    subprocess.run(
        [sys.executable, archivo],
        check=True
    )

def renderizar_parte_cerebro():
    parte = os.environ.get("ANIMAX_PARTE", "1")
    inicio = os.environ.get("ANIMAX_FRAME_START", "1")
    final = os.environ.get("ANIMAX_FRAME_END", "480")

    if parte not in ("1", "2", "3"):
        raise ValueError("Numero de parte no valido.")

    inicio = int(inicio)
    final = int(final)

    rangos = {
        "1": (1, 480),
        "2": (481, 960),
        "3": (961, 1440)
    }

    if (inicio, final) != rangos[parte]:
        raise ValueError("El intervalo no corresponde a la parte.")

    print("ANIMAX STUDIO - RENDER POR PARTES")
    print("Parte:", parte)
    print("Fotogramas:", inicio, "-", final)

    ejecutar_blender("escena_cerebro.py")

    print("PARTE", parte, "RENDERIZADA.")

def ensamblar_cerebro():
    carpeta_frames = os.path.join(
        "videos",
        "frames"
    )

    patron = os.path.join(
        carpeta_frames,
        "ANIMAX_cerebro_%04d.png"
    )

    archivos = [
        os.path.join(
            carpeta_frames,
            "ANIMAX_cerebro_{:04d}.png".format(numero)
        )
        for numero in range(1, 1441)
    ]

    faltantes = [
        archivo for archivo in archivos
        if not os.path.isfile(archivo)
    ]

    if faltantes:
        raise FileNotFoundError(
            "Faltan fotogramas. Primer archivo faltante: "
            + faltantes[0]
        )

    print("1. Uniendo los 1440 fotogramas...")

    video = os.path.join(
        "videos",
        "ANIMAX_cerebro_preview.mp4"
    )

    comando = [
        "ffmpeg",
        "-y",
        "-framerate", "24",
        "-start_number", "1",
        "-i", patron,
        "-frames:v", "1440",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "20",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        video
    ]

    subprocess.run(comando, check=True)

    if not os.path.isfile(video) or os.path.getsize(video) == 0:
        raise RuntimeError("No se pudo crear el video base.")

    print("2. Generando narracion...")
    ejecutar_python("generar_audio.py")

    print("3. Generando musica...")
    ejecutar_python("generar_musica.py")

    print("4. Ensamblando video final...")
    ejecutar_python("ensamblar_video.py")

    print("ANIMAX WORLD: VIDEO COMPLETO GENERADO.")

def ejecutar_generador():
    modo = os.environ.get("ANIMAX_MODO", "prueba")

    mostrar_menu()
    print("Modo seleccionado:", modo)

    if modo == "prueba":
        print("Motor central funcionando correctamente.")
        return

    if modo == "2d":
        duracion = os.environ.get("DURACION", "5")

        if duracion not in ("5", "10"):
            raise ValueError("Duracion no valida.")

        entorno = os.environ.copy()
        entorno["DURACION"] = duracion

        subprocess.run(
            [sys.executable, "main.py"],
            env=entorno,
            check=True
        )
        return

    if modo in ("3d_prueba", "3d_preview", "3d_completo"):
        argumentos = []

        if modo == "3d_prueba":
            argumentos = ["--prueba"]
        elif modo == "3d_preview":
            argumentos = ["--vista-previa"]

        ejecutar_blender(
            "escena_blender.py",
            argumentos
        )
        return

    if modo == "cerebro_parte":
        renderizar_parte_cerebro()
        return

    if modo == "cerebro_ensamblar":
        ensamblar_cerebro()
        return

    if modo == "cerebro_3d":
        raise RuntimeError(
            "Usa el flujo dividido de GitHub Actions "
            "para generar el cerebro."
        )

    raise ValueError("Modo de generacion no valido.")

if __name__ == "__main__":
    ejecutar_generador()
