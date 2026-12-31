import re
import unicodedata

# ==========================================
# ANIMAX STUDIO
# PLANIFICADOR INTELIGENTE DE ESCENAS
# VERSION 2.0
# ==========================================

VERSION = "2.0"


# ==========================================
# NORMALIZAR TEXTO
# ==========================================

def normalizar_texto(texto):

    texto = texto.lower().strip()

    texto = unicodedata.normalize("NFD", texto)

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
            "planetas", "galaxia", "galaxias",
            "estrella", "estrellas", "astronomia"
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
            "naturaleza", "animales", "animal",
            "bosque", "plantas", "ecosistema"
        ],

        "oceano": [
            "oceano", "oceanos", "mar",
            "peces", "submarino", "agua"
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

            patron = r"\b" + re.escape(palabra) + r"\b"

            if re.search(patron, texto):
                return categoria

    return "general"


# ==========================================
# BIBLIOTECA DE ESCENAS
# ==========================================

def obtener_escenas_categoria(tema, categoria):

    estructuras = {

        "universo": [

            {
                "tipo": "introduccion",
                "titulo": tema,
                "descripcion": (
                    "Presentar el universo y mostrar "
                    "la inmensidad del espacio."
                ),
                "visual": "vista_espacial",
                "movimiento": "entrada_animada"
            },

            {
                "tipo": "formacion",
                "titulo": "EL NACIMIENTO DE LAS ESTRELLAS",
                "descripcion": (
                    "Mostrar regiones espaciales y "
                    "la formacion de estrellas."
                ),
                "visual": "estrellas",
                "movimiento": "aparicion_progresiva"
            },

            {
                "tipo": "exploracion",
                "titulo": "PLANETAS Y GALAXIAS",
                "descripcion": (
                    "Explorar planetas, galaxias "
                    "y otros elementos del universo."
                ),
                "visual": "planetas_galaxias",
                "movimiento": "movimiento_dinamico"
            },

            {
                "tipo": "conclusion",
                "titulo": "UN UNIVERSO POR DESCUBRIR",
                "descripcion": (
                    "Cerrar el recorrido por el universo "
                    "con la identidad de ANIMAX STUDIO."
                ),
                "visual": "cierre_espacial",
                "movimiento": "transicion_final"
            }
        ],

        "dinosaurios": [

            {
                "tipo": "introduccion",
                "titulo": tema,
                "descripcion": (
                    "Presentar el mundo prehistorico "
                    "y sus antiguos habitantes."
                ),
                "visual": "mundo_prehistorico",
                "movimiento": "entrada_animada"
            },

            {
                "tipo": "caracteristicas",
                "titulo": "¿COMO ERAN?",
                "descripcion": (
                    "Mostrar caracteristicas y "
                    "apariencia de los dinosaurios."
                ),
                "visual": "dinosaurios",
                "movimiento": "aparicion_progresiva"
            },

            {
                "tipo": "vida",
                "titulo": "SU VIDA EN LA TIERRA",
                "descripcion": (
                    "Presentar su entorno, alimentacion "
                    "y formas de vida."
                ),
                "visual": "habitat_prehistorico",
                "movimiento": "movimiento_dinamico"
            },

            {
                "tipo": "conclusion",
                "titulo": "EL MUNDO PREHISTORICO",
                "descripcion": (
                    "Finalizar el recorrido por "
                    "la era de los dinosaurios."
                ),
                "visual": "cierre",
                "movimiento": "transicion_final"
            }
        ],

        "oceano": [

            {
                "tipo": "introduccion",
                "titulo": tema,
                "descripcion": (
                    "Presentar los oceanos y "
                    "su inmenso mundo submarino."
                ),
                "visual": "superficie_oceanica",
                "movimiento": "entrada_animada"
            },

            {
                "tipo": "ecosistema",
                "titulo": "VIDA BAJO EL AGUA",
                "descripcion": (
                    "Mostrar peces, plantas marinas "
                    "y ecosistemas submarinos."
                ),
                "visual": "vida_marina",
                "movimiento": "aparicion_progresiva"
            },

            {
                "tipo": "exploracion",
                "titulo": "LAS PROFUNDIDADES",
                "descripcion": (
                    "Explorar diferentes zonas "
                    "y ambientes del oceano."
                ),
                "visual": "profundidades",
                "movimiento": "movimiento_dinamico"
            },

            {
                "tipo": "conclusion",
                "titulo": "EL MUNDO MARINO",
                "descripcion": (
                    "Concluir el recorrido por "
                    "los ecosistemas oceanicos."
                ),
                "visual": "cierre_oceanico",
                "movimiento": "transicion_final"
            }
        ],

        "anatomia": [

            {
                "tipo": "introduccion",
                "titulo": tema,
                "descripcion": (
                    "Presentar el organo o elemento "
                    "del cuerpo humano."
                ),
                "visual": "presentacion_anatomica",
                "movimiento": "entrada_animada"
            },

            {
                "tipo": "estructura",
                "titulo": "SU ESTRUCTURA",
                "descripcion": (
                    "Mostrar las partes y "
                    "la estructura del organo."
                ),
                "visual": "estructura_anatomica",
                "movimiento": "aparicion_progresiva"
            },

            {
                "tipo": "funcion",
                "titulo": "¿COMO FUNCIONA?",
                "descripcion": (
                    "Explicar visualmente su funcionamiento "
                    "y su importancia."
                ),
                "visual": "funcion_anatomica",
                "movimiento": "movimiento_dinamico"
            },

            {
                "tipo": "conclusion",
                "titulo": "EL CUERPO HUMANO",
                "descripcion": (
                    "Concluir la explicacion "
                    "y presentar ANIMAX STUDIO."
                ),
                "visual": "cierre_anatomico",
                "movimiento": "transicion_final"
            }
        ],

        "ciencia": [

            {
                "tipo": "introduccion",
                "titulo": tema,
                "descripcion": (
                    "Introducir el tema cientifico "
                    "y despertar curiosidad."
                ),
                "visual": "presentacion_cientifica",
                "movimiento": "entrada_animada"
            },

            {
                "tipo": "observacion",
                "titulo": "OBSERVEMOS",
                "descripcion": (
                    "Presentar el fenomeno "
                    "o elemento que se estudiara."
                ),
                "visual": "observacion",
                "movimiento": "aparicion_progresiva"
            },

            {
                "tipo": "explicacion",
                "titulo": "¿COMO SUCEDE?",
                "descripcion": (
                    "Mostrar los procesos y "
                    "principios relacionados con el tema."
                ),
                "visual": "proceso_cientifico",
                "movimiento": "movimiento_dinamico"
            },

            {
                "tipo": "conclusion",
                "titulo": "DESCUBRE LA CIENCIA",
                "descripcion": (
                    "Resumir el tema y cerrar "
                    "la presentacion cientifica."
                ),
                "visual": "cierre_cientifico",
                "movimiento": "transicion_final"
            }
        ],

        "naturaleza": [

            {
                "tipo": "introduccion",
                "titulo": tema,
                "descripcion": (
                    "Presentar el entorno natural "
                    "y sus elementos."
                ),
                "visual": "paisaje_natural",
                "movimiento": "entrada_animada"
            },

            {
                "tipo": "biodiversidad",
                "titulo": "VIDA EN LA NATURALEZA",
                "descripcion": (
                    "Mostrar animales, plantas "
                    "y diferentes seres vivos."
                ),
                "visual": "biodiversidad",
                "movimiento": "aparicion_progresiva"
            },

            {
                "tipo": "ecosistema",
                "titulo": "COMO SE RELACIONAN",
                "descripcion": (
                    "Presentar las relaciones "
                    "entre los seres vivos y su entorno."
                ),
                "visual": "ecosistema",
                "movimiento": "movimiento_dinamico"
            },

            {
                "tipo": "conclusion",
                "titulo": "NUESTRO PLANETA",
                "descripcion": (
                    "Concluir destacando "
                    "la importancia de la naturaleza."
                ),
                "visual": "cierre_natural",
                "movimiento": "transicion_final"
            }
        ],

        "tecnologia": [

            {
                "tipo": "introduccion",
                "titulo": tema,
                "descripcion": (
                    "Presentar la tecnologia "
                    "que se explorara."
                ),
                "visual": "presentacion_tecnologica",
                "movimiento": "entrada_animada"
            },

            {
                "tipo": "componentes",
                "titulo": "SUS COMPONENTES",
                "descripcion": (
                    "Mostrar los elementos "
                    "que forman parte de la tecnologia."
                ),
                "visual": "componentes",
                "movimiento": "aparicion_progresiva"
            },

            {
                "tipo": "funcionamiento",
                "titulo": "¿COMO FUNCIONA?",
                "descripcion": (
                    "Representar su funcionamiento "
                    "y sus aplicaciones."
                ),
                "visual": "funcionamiento_tecnologico",
                "movimiento": "movimiento_dinamico"
            },

            {
                "tipo": "conclusion",
                "titulo": "TECNOLOGIA E INNOVACION",
                "descripcion": (
                    "Concluir mostrando "
                    "su importancia y aplicaciones."
                ),
                "visual": "cierre_tecnologico",
                "movimiento": "transicion_final"
            }
        ],

        "historia": [

            {
                "tipo": "introduccion",
                "titulo": tema,
                "descripcion": (
                    "Presentar la epoca "
                    "y el contexto historico."
                ),
                "visual": "epoca_historica",
                "movimiento": "entrada_animada"
            },

            {
                "tipo": "origen",
                "titulo": "SUS ORIGENES",
                "descripcion": (
                    "Mostrar el origen "
                    "del acontecimiento o civilizacion."
                ),
                "visual": "origen_historico",
                "movimiento": "aparicion_progresiva"
            },

            {
                "tipo": "desarrollo",
                "titulo": "SU DESARROLLO",
                "descripcion": (
                    "Presentar acontecimientos "
                    "y cambios importantes."
                ),
                "visual": "desarrollo_historico",
                "movimiento": "movimiento_dinamico"
            },

            {
                "tipo": "conclusion",
                "titulo": "SU LEGADO",
                "descripcion": (
                    "Concluir mostrando "
                    "su legado historico."
                ),
                "visual": "cierre_historico",
                "movimiento": "transicion_final"
            }
        ]
    }

    if categoria in estructuras:
        return estructuras[categoria]

    return [

        {
            "tipo": "introduccion",
            "titulo": tema,
            "descripcion": (
                "Presentar el tema "
                "y captar la atencion."
            ),
            "visual": "presentacion",
            "movimiento": "entrada_animada"
        },

        {
            "tipo": "explicacion",
            "titulo": "IDEA PRINCIPAL",
            "descripcion": (
                "Introducir el concepto "
                "principal del tema."
            ),
            "visual": "concepto",
            "movimiento": "aparicion_progresiva"
        },

        {
            "tipo": "desarrollo",
            "titulo": "DESCUBRE MAS",
            "descripcion": (
                "Mostrar detalles, ejemplos "
                "y elementos importantes."
            ),
            "visual": "desarrollo",
            "movimiento": "movimiento_dinamico"
        },

        {
            "tipo": "conclusion",
            "titulo": "ANIMAX STUDIO",
            "descripcion": (
                "Finalizar la presentacion "
                "y mostrar la identidad del canal."
            ),
            "visual": "cierre",
            "movimiento": "transicion_final"
        }
    ]


# ==========================================
# CREAR ESTRUCTURA DE ESCENAS
# ==========================================

def crear_estructura(tema, categoria):

    escenas = obtener_escenas_categoria(
        tema,
        categoria
    )

    resultado = []

    for indice, escena in enumerate(escenas):

        nueva_escena = escena.copy()

        nueva_escena["numero"] = indice + 1

        resultado.append(nueva_escena)

    return resultado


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

    if (
        not isinstance(duracion, int)
        or isinstance(duracion, bool)
        or not 5 <= duracion <= 60
    ):
        raise ValueError("Duracion no valida. Usa de 5 a 60 segundos.")

    tema = tema.strip()

    categoria = analizar_tema(tema)

    escenas = crear_estructura(
        tema,
        categoria
    )

    distribuir_duracion(
        escenas,
        duracion
    )

    plan = {
        "version": VERSION,
        "motor": "ANIMAX STUDIO",
        "tema": tema,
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

    print("Version:", plan["version"])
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

