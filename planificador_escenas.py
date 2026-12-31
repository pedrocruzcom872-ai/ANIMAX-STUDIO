
import re
import unicodedata

# ==========================================
# ANIMAX STUDIO
# PLANIFICADOR INTELIGENTE DE ESCENAS
# VERSION 1.0
# ==========================================

VERSION = "1.0"


# ==========================================
# NORMALIZAR TEXTO
# ==========================================

def normalizar_texto(texto):

    texto = texto.lower().strip()

    texto = unicodedata.normalize(
        "NFD",
        texto
    )

    texto = "".join(
        caracter
        for caracter in texto
        if unicodedata.category(caracter) != "Mn"
    )

    return texto


# ==========================================
# ANALIZAR EL TEMA
# ==========================================

def analizar_tema(tema):

    texto = normalizar_texto(tema)

    categorias = {
        "universo": [
            "universo", "espacio", "planeta",
            "galaxia", "estrella", "astronomia"
        ],

        "dinosaurios": [
            "dinosaurio", "dinosaurios",
            "prehistoria", "jurasico"
        ],

        "ciencia": [
            "ciencia", "fisica", "quimica",
            "experimento", "energia"
        ],

        "naturaleza": [
            "naturaleza", "animales", "bosque",
            "plantas", "ecosistema"
        ],

        "oceano": [
            "oceano", "mar", "peces",
            "submarino", "agua"
        ],

        "anatomia": [
            "corazon", "cerebro", "cuerpo",
            "anatomia", "organos"
        ],

        "tecnologia": [
            "tecnologia", "robot", "computadora",
            "inteligencia artificial", "internet"
        ],

        "historia": [
            "historia", "civilizacion",
            "antiguo", "antigua", "imperio"
        ]
    }

    for categoria, palabras in categorias.items():

        for palabra in palabras:

            if palabra in texto:
                return categoria

    return "general"


# ==========================================
# CREAR ESTRUCTURA DE ESCENAS
# ==========================================

def crear_estructura(tema, categoria):

    return [

        {
            "numero": 1,
            "tipo": "introduccion",
            "titulo": tema,
            "descripcion": (
                "Presentar el tema y captar "
                "la atencion del espectador."
            ),
            "visual": "presentacion",
            "movimiento": "entrada_animada"
        },

        {
            "numero": 2,
            "tipo": "explicacion",
            "titulo": "¿Que es?",
            "descripcion": (
                "Introducir y explicar "
                "el concepto principal."
            ),
            "visual": categoria,
            "movimiento": "aparicion_progresiva"
        },

        {
            "numero": 3,
            "tipo": "desarrollo",
            "titulo": "Descubre mas",
            "descripcion": (
                "Mostrar caracteristicas, "
                "detalles y elementos importantes."
            ),
            "visual": categoria,
            "movimiento": "movimiento_dinamico"
        },

        {
            "numero": 4,
            "tipo": "conclusion",
            "titulo": "ANIMAX STUDIO",
            "descripcion": (
                "Finalizar el contenido y "
                "mostrar la identidad del canal."
            ),
            "visual": "cierre",
            "movimiento": "transicion_final"
        }

    ]


# ==========================================
# DISTRIBUIR DURACION
# ==========================================

def distribuir_duracion(escenas, duracion):

    cantidad = len(escenas)

    duracion_base = duracion // cantidad
    restante = duracion % cantidad

    for indice, escena in enumerate(escenas):

        escena["duracion"] = duracion_base

        if indice < restante:
            escena["duracion"] += 1


# ==========================================
# CREAR PLAN DE PRODUCCION
# ==========================================

def crear_plan(tema, duracion):

    if not isinstance(tema, str) or not tema.strip():
        raise ValueError("El tema no puede estar vacio.")

    if not 5 <= duracion <= 60:
        raise ValueError("Duracion no valida.")

    categoria = analizar_tema(tema)

    escenas = crear_estructura(
        tema.strip(),
        categoria
    )

    distribuir_duracion(
        escenas,
        duracion
    )

    plan = {
        "version": VERSION,
        "motor": "ANIMAX STUDIO",
        "tema": tema.strip(),
        "categoria": categoria,
        "duracion_total": duracion,
        "cantidad_escenas": len(escenas),
        "escenas": escenas
    }

    return plan


# ==========================================
# MOSTRAR PLAN
# ==========================================

def mostrar_plan(plan):

    print("")
    print("================================")
    print("ANIMAX STUDIO")
    print("PLAN DE PRODUCCION")
    print("================================")

    print("Tema:", plan["tema"])
    print("Categoria:", plan["categoria"])
    print("Duracion:", plan["duracion_total"], "segundos")
    print("Escenas:", plan["cantidad_escenas"])

    print("--------------------------------")

    for escena in plan["escenas"]:

        print("")
        print("ESCENA:", escena["numero"])
        print("Tipo:", escena["tipo"])
        print("Titulo:", escena["titulo"])
        print("Descripcion:", escena["descripcion"])
        print("Visual:", escena["visual"])
        print("Movimiento:", escena["movimiento"])
        print("Duracion:", escena["duracion"], "segundos")

    print("")
    print("================================")
    print("PLANIFICACION COMPLETADA")
    print("================================")


# ==========================================
# INICIO
# ==========================================

if __name__ == "__main__":

    tema = input("Escribe el tema del video: ")

    duracion_texto = input(
        "Duracion del video (5-60 segundos): "
    )

    try:

        duracion = int(duracion_texto)

        plan = crear_plan(
            tema,
            duracion
        )

        mostrar_plan(plan)

    except ValueError as error:

        print("ERROR:", error)
