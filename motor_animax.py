
import os
import sys
import shutil
import subprocess

VERSION = "1.8"

TIPOS_PRODUCCION = (
    "animacion_2d",
    "animacion_3d",
    "documental",
    "educativo",
    "imagen"
)


# ==========================================
# ANIMAX STUDIO - MOTOR CENTRAL
# ==========================================

def mostrar_menu():

    print("================================")
    print("       ANIMAX STUDIO")
    print("       MOTOR CENTRAL")
    print("================================")
    print("Version:", VERSION)


# ==========================================
# LEER TIPO DE PRODUCCION
# ==========================================

def obtener_tipo_produccion():

    tipo = os.environ.get(
        "ANIMAX_TIPO_PRODUCCION",
        "educativo"
    ).strip().lower()

    if tipo not in TIPOS_PRODUCCION:
        raise ValueError(
            "Tipo de produccion no valido: " + tipo
        )

    return tipo


# ==========================================
# EJECUTAR BLENDER
# ==========================================

def ejecutar_blender(archivo, argumentos=None, entorno=None):

    blender = shutil.which("blender")

    if not blender:
        raise RuntimeError("Blender no esta instalado.")

    if not os.path.isfile(archivo):
        raise FileNotFoundError(
            "No se encontro el archivo: " + archivo
        )

    comando = [
        blender,
        "-b",
        "-t", "2",
        "--python-exit-code", "1",
        "-P", archivo
    ]

    if argumentos:
        comando += ["--"] + argumentos

    subprocess.run(
        comando,
        check=True,
        env=entorno
    )


# ==========================================
# EJECUTAR SCRIPTS PYTHON
# ==========================================

def ejecutar_python(archivo, entorno=None):

    if not os.path.isfile(archivo):
        raise FileNotFoundError(
            "No se encontro el archivo: " + archivo
        )

    subprocess.run(
        [sys.executable, archivo],
        check=True,
        env=entorno
    )


# ==========================================
# PRUEBA CORTA DEL CEREBRO
# ==========================================

def probar_cerebro():

    print("================================")
    print("ANIMAX STUDIO - PRUEBA DEL CEREBRO")
    print("Fotogramas esperados: 48")
    print("Duracion representada: 2 segundos")
    print("================================")

    entorno = os.environ.copy()

    entorno["ANIMAX_PRUEBA"] = "1"
    entorno["ANIMAX_FRAME_START"] = "1"
    entorno["ANIMAX_FRAME_END"] = "48"

    ejecutar_blender(
        "escena_cerebro.py",
        entorno=entorno
    )

    carpeta = os.path.join("videos", "prueba_frames")

    faltantes = []

    for numero in range(1, 49):

        archivo = os.path.join(
            carpeta,
            "ANIMAX_cerebro_{:04d}.png".format(numero)
        )

        if not os.path.isfile(archivo):
            faltantes.append(numero)

    if faltantes:
        raise RuntimeError(
            "Faltan fotogramas de prueba: {}".format(
                faltantes
            )
        )

    print("PRUEBA COMPLETADA: 48 fotogramas encontrados.")


# ==========================================
# RENDERIZAR PARTE DEL CEREBRO
# ==========================================

def renderizar_parte_cerebro():

    parte = os.environ.get("ANIMAX_PARTE", "1")

    inicio = int(os.environ.get("ANIMAX_FRAME_START", "1"))
    final = int(os.environ.get("ANIMAX_FRAME_END", "480"))

    rangos = {
        "1": (1, 480),
        "2": (481, 960),
        "3": (961, 1440)
    }

    if parte not in rangos:
        raise ValueError("Numero de parte no valido.")

    if (inicio, final) != rangos[parte]:
        raise ValueError(
            "El intervalo no corresponde a la parte."
        )

    entorno = os.environ.copy()
    entorno["ANIMAX_PRUEBA"] = "0"

    ejecutar_blender(
        "escena_cerebro.py",
        entorno=entorno
    )

    carpeta = os.path.join("videos", "frames")
    faltantes = []

    for numero in range(inicio, final + 1):

        archivo = os.path.join(
            carpeta,
            "ANIMAX_cerebro_{:04d}.png".format(numero)
        )

        if not os.path.isfile(archivo):
            faltantes.append(numero)

    if faltantes:
        raise RuntimeError(
            "Faltan fotogramas: {}".format(faltantes[:20])
        )

    print("PARTE", parte, "RENDERIZADA CORRECTAMENTE.")


# ==========================================
# COMPROBAR DURACION DEL VIDEO
# ==========================================

def comprobar_duracion(video):

    ffprobe = shutil.which("ffprobe")

    if not ffprobe:
        raise RuntimeError("FFprobe no esta instalado.")

    resultado = subprocess.run(
        [
            ffprobe,
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            video
        ],
        capture_output=True,
        text=True,
        check=True
    )

    duracion = float(resultado.stdout.strip())

    if duracion < 59 or duracion > 61:
        raise RuntimeError(
            "Duracion incorrecta: {} segundos".format(duracion)
        )

    print("Duracion comprobada:", duracion)


# ==========================================
# ENSAMBLAR VIDEO DEL CEREBRO
# ==========================================

def ensamblar_cerebro():

    carpeta_frames = os.path.join("videos", "frames")

    patron = os.path.join(
        carpeta_frames,
        "ANIMAX_cerebro_%04d.png"
    )

    print("Comprobando los 1440 fotogramas...")

    faltantes = []

    for numero in range(1, 1441):

        archivo = os.path.join(
            carpeta_frames,
            "ANIMAX_cerebro_{:04d}.png".format(numero)
        )

        if not os.path.isfile(archivo):
            faltantes.append(numero)

    if faltantes:
        raise FileNotFoundError(
            "Faltan fotogramas: {}".format(faltantes[:20])
        )

    video = os.path.join(
        "videos",
        "ANIMAX_cerebro_preview.mp4"
    )

    subprocess.run(
        [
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
        ],
        check=True
    )

    comprobar_duracion(video)

    ejecutar_python("generar_audio.py")
    ejecutar_python("generar_musica.py")
    ejecutar_python("ensamblar_video.py")

    video_final = os.path.join(
        "videos",
        "ANIMAX_WORLD_CEREBRO_FINAL.mp4"
    )

    if not os.path.isfile(video_final):
        raise RuntimeError("No se genero el video final.")

    if os.path.getsize(video_final) == 0:
        raise RuntimeError("El video final esta vacio.")

    comprobar_duracion(video_final)

    print("VIDEO COMPLETO GENERADO.")


# ==========================================
# GENERADOR GENERAL 2D
# ==========================================

def generar_2d():

    tema = os.environ.get(
        "ANIMAX_TEMA",
        "El universo"
    )

    duracion = os.environ.get(
        "ANIMAX_DURACION",
        "10"
    )

    tipo = obtener_tipo_produccion()

    if not tema.strip():
        raise ValueError("Debes indicar un tema.")

    if tipo != "animacion_2d":
        raise RuntimeError(
            "El modo 2d_general necesita el tipo "
            "'animacion_2d'. Los otros motores todavia "
            "estan en desarrollo."
        )

    entorno = os.environ.copy()

    entorno["ANIMAX_TEMA"] = tema
    entorno["ANIMAX_DURACION"] = duracion
    entorno["ANIMAX_TIPO_PRODUCCION"] = tipo

    print("================================")
    print("ANIMAX STUDIO - GENERADOR 2D")
    print("Tema:", tema)
    print("Duracion:", duracion)
    print("Tipo:", tipo)
    print("================================")

    ejecutar_python(
        "generador_2d.py",
        entorno=entorno
    )


# ==========================================
# EJECUTAR GENERADOR
# ==========================================

def ejecutar_generador():

    modo = os.environ.get("ANIMAX_MODO", "prueba")

    mostrar_menu()

    print("Modo seleccionado:", modo)

    if modo == "prueba":
        print("Motor central funcionando correctamente.")
        return

    if modo == "cerebro_prueba":
        probar_cerebro()
        return

    # 2D ANTERIOR: CORAZON
    if modo == "2d":

        duracion = os.environ.get("DURACION", "5")

        if duracion not in ("5", "10"):
            raise ValueError("Duracion no valida.")

        entorno = os.environ.copy()
        entorno["DURACION"] = duracion

        ejecutar_python("main.py", entorno=entorno)
        return

    # GENERADOR GENERAL 2D
    if modo == "2d_general":
        generar_2d()
        return

    # SISTEMA 3D DEL CORAZON
    if modo in (
        "3d_prueba",
        "3d_preview",
        "3d_completo"
    ):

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


# ==========================================
# INICIO DEL MOTOR
# ==========================================

if __name__ == "__main__":
    ejecutar_generador()
