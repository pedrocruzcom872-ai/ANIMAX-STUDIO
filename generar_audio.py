
import asyncio
import os
import edge_tts

# ==========================================
# ANIMAX STUDIO - GENERADOR DE VOZ
# Version 1.0
# ==========================================

VOZ = "es-MX-JorgeNeural"
VELOCIDAD = "-5%"
TONO = "-2Hz"

CARPETA = "videos"

ARCHIVO_AUDIO = os.path.join(
    CARPETA,
    "ANIMAX_cerebro_narracion.mp3"
)

ARCHIVO_SUBTITULOS = os.path.join(
    CARPETA,
    "ANIMAX_cerebro_subtitulos.srt"
)

GUION = """
¿Sabías que el cerebro humano es uno de los órganos más complejos del cuerpo?
Es el centro de control de nuestro organismo.

Está formado por distintas regiones que trabajan en conjunto.
Cada una participa en funciones esenciales para nuestra vida.

A través de millones de neuronas, el cerebro recibe y procesa información,
permitiéndonos interpretar lo que sucede a nuestro alrededor.

También participa en la memoria y el aprendizaje,
ayudándonos a adquirir conocimientos y recordar experiencias.

Coordina movimientos, procesa sensaciones y participa
en funciones vitales como la respiración y el ritmo cardíaco.

El cerebro es una maravilla de la biología humana.
Descubre más ciencia en ANIMAX WORLD.
"""

async def generar_narracion():

    os.makedirs(CARPETA, exist_ok=True)

    comunicacion = edge_tts.Communicate(
        GUION,
        VOZ,
        rate=VELOCIDAD,
        pitch=TONO
    )

    subtitulos = edge_tts.SubMaker()

    with open(ARCHIVO_AUDIO, "wb") as audio:

        async for fragmento in comunicacion.stream():

            if fragmento["type"] == "audio":
                audio.write(fragmento["data"])

            elif fragmento["type"] == "WordBoundary":
                subtitulos.feed(fragmento)

    with open(
        ARCHIVO_SUBTITULOS,
        "w",
        encoding="utf-8"
    ) as archivo:

        archivo.write(subtitulos.get_srt())

    print("================================")
    print("ANIMAX STUDIO - GENERADOR DE VOZ")
    print("================================")
    print("Voz:", VOZ)
    print("Narracion generada correctamente.")
    print("Audio:", ARCHIVO_AUDIO)
    print("Subtitulos:", ARCHIVO_SUBTITULOS)

if __name__ == "__main__":
    asyncio.run(generar_narracion())
