
import os
import wave
import numpy as np

# ==========================================
# ANIMAX STUDIO - GENERADOR DE MUSICA
# Version 1.0
# ==========================================

CARPETA = "videos"
ARCHIVO = os.path.join(
    CARPETA,
    "ANIMAX_musica_documental.wav"
)

DURACION = 60
FRECUENCIA = 24000

def crear_musica():

    os.makedirs(CARPETA, exist_ok=True)

    total = DURACION * FRECUENCIA
    tiempo = np.arange(total) / FRECUENCIA

    musica = np.zeros(total, dtype=np.float64)

    # Acordes ambientales originales
    acordes = [
        [130.81, 164.81, 196.00],
        [110.00, 138.59, 164.81],
        [146.83, 174.61, 220.00],
        [123.47, 155.56, 185.00]
    ]

    duracion_acorde = 15

    for numero, notas in enumerate(acordes):

        inicio = numero * duracion_acorde
        fin = inicio + duracion_acorde

        mascara = (
            (tiempo >= inicio) &
            (tiempo < fin)
        )

        t = tiempo[mascara] - inicio

        envolvente = np.sin(
            np.pi * t / duracion_acorde
        ) ** 0.5

        for frecuencia in notas:

            onda = np.sin(
                2 * np.pi * frecuencia * t
            )

            armonicos = 0.25 * np.sin(
                2 * np.pi * frecuencia * 2 * t
            )

            musica[mascara] += (
                onda + armonicos
            ) * envolvente * 0.07

    # Movimiento ambiental suave
    pulso = (
        0.85 +
        0.15 * np.sin(2 * np.pi * 0.08 * tiempo)
    )

    musica *= pulso

    # Entrada y salida gradual
    entrada = np.minimum(tiempo / 4, 1)
    salida = np.minimum(
        (DURACION - tiempo) / 5,
        1
    )

    musica *= entrada * salida

    # Normalizar volumen
    pico = np.max(np.abs(musica))

    if pico > 0:
        musica = musica / pico * 0.18

    # Convertir a audio de 16 bits
    audio = np.int16(
        musica * 32767
    )

    # Guardar WAV estéreo
    estereo = np.column_stack((audio, audio))

    with wave.open(ARCHIVO, "wb") as archivo:

        archivo.setnchannels(2)
        archivo.setsampwidth(2)
        archivo.setframerate(FRECUENCIA)

        archivo.writeframes(
            estereo.tobytes()
        )

    print("================================")
    print("ANIMAX STUDIO - MUSICA")
    print("================================")
    print("Musica original generada.")
    print("Duracion:", DURACION, "segundos")
    print("Archivo:", ARCHIVO)

if __name__ == "__main__":
    crear_musica()
