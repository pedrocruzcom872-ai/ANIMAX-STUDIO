
from pathlib import Path
import subprocess

PROJECT_NAME = "ANIMAX STUDIO"

def mostrar_menu():
    print("=" * 40)
    print(PROJECT_NAME)
    print("GENERADOR DE VIDEOS CINEMATOGRÁFICOS")
    print("=" * 40)

    print("1. Video de 5 segundos")
    print("2. Video de 10 segundos")

def preparar_proyecto(duracion):
    print("\nPreparando proyecto...")
    print(f"Duración: {duracion} segundos")
    print("Formato: Horizontal 1920x1080")
    print("Estilo: Cinematográfico 3D")
    print("Narración: Español")
    print("\nANIMAX STUDIO está listo para comenzar.")

if __name__ == "__main__":
    mostrar_menu()
    opcion = input("\nElige una opción: ")

    if opcion == "1":
        preparar_proyecto(5)
    elif opcion == "2":
        preparar_proyecto(10)
    else:
        print("Opción no válida.")
