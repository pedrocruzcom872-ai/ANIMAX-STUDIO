
import os
import sys
import shutil
import subprocess

VERSION = "1.3"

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
        blender, "-b", "-t", "2",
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

    if modo == "cerebro_3d":

        print("1. Generando narracion...")
        ejecutar_python("generar_audio.py")

        print("2. Generando musica...")
        ejecutar_python("generar_musica.py")

        print("3. Renderizando cerebro 3D...")
        ejecutar_blender("escena_cerebro.py")

        print("4. Ensamblando video final...")
        ejecutar_python("ensamblar_video.py")

        print("ANIMAX WORLD: VIDEO COMPLETO GENERADO.")
        return

    raise ValueError("Modo de generacion no valido.")

if __name__ == "__main__":
    ejecutar_generador()
