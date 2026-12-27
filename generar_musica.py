
import os
import wave
import numpy as np

# ==========================================
# ANIMAX STUDIO - GENERADOR DE MUSICA
# Version 1.1 - DOCUMENTAL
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

    acordes = [
        [130.81, 164.81, 196.00],
        [110.00, 138.59, 164.81],
        [146.83, 174.61, 220.00],
        [123.47, 155.56, 185.00]
    ]

    duracion_acorde = 15
    transicion = 2.5

    for numero, notas in enumerate(acordes):

        inicio = numero * duracion_acorde
        fin = inicio + duracion_acorde

        mascara = (
            (tiempo >= inicio) &
            (tiempo < fin)
        )

        t = tiempo[mascara] - inicio

        # TRANSICIONES SUAVES
        entrada = np.minimum(t / transicion, 1)

        salida = np.minimum(
            (duracion_acorde - t) / transicion,
            1
        )

        envolvente = np.minimum(entrada, salida)

        # CAPAS ARMONICAS
        for frecuencia in notas:

            fundamental = np.sin(
                2 * np.pi * frecuencia * t
            )

            armonico = 0.30 * np.sin(
                2 * np.pi * frecuencia * 2 * t
            )

            armonico_suave = 0.12 * np.sin(
                2 * np.pi * frecuencia * 3 * t
            )

            onda = (
                fundamental +
                armonico +
                armonico_suave
            )

            musica[mascara] += (
                onda * envolvente * 0.035
            )

    # AMBIENTE SUAVE
    pulso = (
        0.92 +
        0.08 * np.sin(
            2 * np.pi * 0.06 * tiempo
        )
    )

    musica *= pulso

    # FUNDIDO GENERAL
    entrada = np.minimum(tiempo / 4, 1)

    salida = np.minimum(
        (DURACION - tiempo) / 5,
        1
    )

    musica *= entrada * salida

    # NORMALIZACION CONTROLADA
    pico = np.max(np.abs(musica))

    if pico > 0:
        musica = musica / pico * 0.16

    audio = np.int16(
        musica * 32767
    )

    # ESTEREO
    estereo = np.column_stack((
        audio,
        audio
    ))

    with wave.open(ARCHIVO, "wb") as archivo:

        archivo.setnchannels(2)
        archivo.setsampwidth(2)
        archivo.setframerate(FRECUENCIA)

        archivo.writeframes(
            estereo.tobytes()
        )

    print("================================")
    print("ANIMAX STUDIO - MUSICA")
    print("VERSION 1.1")
    print("================================")
    print("Musica documental generada.")
    print("Duracion:", DURACION, "segundos")
    print("Frecuencia:", FRECUENCIA, "Hz")
    print("Canales: Estereo")
    print("Archivo:", ARCHIVO)

if __name__ == "__main__":
    crear_musica()
