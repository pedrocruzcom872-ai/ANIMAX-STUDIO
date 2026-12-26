
import os
import sys
import shutil
import subprocess

VERSION = "1.1"

def mostrar_menu():
    print("================================")
    print("       ANIMAX STUDIO")
    print("       MOTOR CENTRAL")
    print("================================")
    print("Version:", VERSION)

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
        blender = shutil.which("blender")

        if not blender:
            raise RuntimeError("Blender no esta instalado.")

        comando = [
            blender, "-b", "-t", "2",
            "--python-exit-code", "1",
            "-P", "escena_blender.py"
        ]

        if modo == "3d_prueba":
            comando += ["--", "--prueba"]
        elif modo == "3d_preview":
            comando += ["--", "--vista-previa"]

        subprocess.run(comando, check=True)
        return

    raise ValueError("Modo de generacion no valido.")

if __name__ == "__main__":
    ejecutar_generador()
