
import os
import sys

# =====================================
# MOTOR CENTRAL ANIMAX STUDIO
# =====================================

VERSION = "1.0"

def mostrar_menu():
    print("================================")
    print("       ANIMAX STUDIO")
    print("       MOTOR CENTRAL")
    print("================================")
    print("Version:", VERSION)
    print("Sistema iniciado correctamente.")

def iniciar_generador():
    mostrar_menu()

    modo = os.environ.get("ANIMAX_MODO", "prueba")

    if modo == "prueba":
        print("Modo de prueba activado.")
    elif modo == "2d":
        print("Generador 2D seleccionado.")
    elif modo == "3d":
        print("Generador 3D seleccionado.")
    else:
        raise ValueError("Modo de generación no válido.")

if __name__ == "__main__":
    iniciar_generador()
