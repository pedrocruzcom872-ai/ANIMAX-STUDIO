import re
import unicodedata

# ==========================================
# ANIMAX STUDIO
# PLANIFICADOR INTELIGENTE DE ESCENAS
# VERSION 3.0
# ==========================================

VERSION = "3.0"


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

    texto = re.sub(r"\s+", " ", texto)

    return texto


# ==========================================
# DETECTAR PALABRAS Y FRASES
# ==========================================

def contiene(texto, palabras):

    for palabra in palabras:

        patron = r"(?<!\w)" + re.escape(palabra) + r"(?!\w)"

        if re.search(patron, texto):
            return True

    return False


# ==========================================
# IDENTIFICAR SUBTEMA
# ==========================================

def detectar_subtema(tema):

    texto = normalizar_texto(tema)

    # ANATOMIA

    if contiene(texto, [
        "cerebro",
        "cerebro humano",
        "mente humana",
        "neuronas",
        "neuronas humanas"
    ]):
        return "cerebro"

    if contiene(texto, [
        "corazon",
        "corazon humano",
        "latidos",
        "sistema circulatorio"
    ]):
        return "corazon"

    if contiene(texto, [
        "pulmones",
        "sistema respiratorio"
    ]):
        return "pulmones"

    if contiene(texto, [
        "cuerpo humano",
        "anatomia humana",
        "organos"
    ]):
        return "cuerpo_humano"

    # UNIVERSO

    if contiene(texto, [
        "sistema solar",
        "planetas del sistema solar",
        "planetas"
    ]):
        return "sistema_solar"

    if contiene(texto, [
        "galaxia",
        "galaxias",
        "via lactea"
    ]):
        return "galaxias"

    if contiene(texto, [
        "estrellas",
        "estrella",
        "sol"
    ]):
        return "estrellas"

    if contiene(texto, [
        "universo",
        "espacio",
        "astronomia"
    ]):
        return "universo"

    # DINOSAURIOS

    if contiene(texto, [
        "tiranosaurio",
        "t rex",
        "tyrannosaurus",
        "velociraptor",
        "triceratops",
        "braquiosaurio"
    ]):
        return "dinosaurios"

    if contiene(texto, [
        "dinosaurio",
        "dinosaurios",
        "prehistoria",
        "jurasico"
    ]):
        return "dinosaurios"

    # CIVILIZACIONES

    if contiene(texto, [
        "roma antigua",
        "imperio romano",
        "antigua roma",
        "romanos"
    ]):
        return "roma_antigua"

    if contiene(texto, [
        "egipto antiguo",
        "antiguo egipto",
        "civilizacion egipcia",
        "faraones"
    ]):
        return "egipto_antiguo"

    if contiene(texto, [
        "mayas",
        "civilizacion maya",
        "cultura maya"
    ]):
        return "civilizacion_maya"

    if contiene(texto, [
        "civilizacion",
        "civilizaciones",
        "historia antigua",
        "imperio"
    ]):
        return "civilizaciones"

    # NATURALEZA Y OCEANO

    if contiene(texto, [
        "oceano",
        "oceanos",
        "mar",
        "submarino",
        "peces"
    ]):
        return "oceano"

    if contiene(texto, [
        "naturaleza",
        "animales",
        "bosque",
        "plantas",
        "ecosistema"
    ]):
        return "naturaleza"

    # TECNOLOGIA

    if contiene(texto, [
        "inteligencia artificial",
        "robot",
        "robots",
        "computadora",
        "internet",
        "tecnologia"
    ]):
        return "tecnologia"

    # CIENCIA

    if contiene(texto, [
        "ciencia",
        "fisica",
        "quimica",
        "experimento",
        "energia"
    ]):
        return "ciencia"

    return "general"


# ==========================================
# IDENTIFICAR CATEGORIA
# ==========================================

def obtener_categoria(subtema):

    categorias = {

        "cerebro": "anatomia",
        "corazon": "anatomia",
        "pulmones": "anatomia",
        "cuerpo_humano": "anatomia",

        "sistema_solar": "universo",
        "galaxias": "universo",
        "estrellas": "universo",
        "universo": "universo",

        "dinosaurios": "dinosaurios",

        "roma_antigua": "historia",
        "egipto_antiguo": "historia",
        "civilizacion_maya": "historia",
        "civilizaciones": "historia",

        "oceano": "oceano",
        "naturaleza": "naturaleza",
        "tecnologia": "tecnologia",
        "ciencia": "ciencia"

    }

    return categorias.get(subtema, "general")


# ==========================================
# CREAR ESCENA
# ==========================================

def crear_escena(
    titulo,
    descripcion,
    visual,
    movimiento,
    objetivo
):

    return {
        "titulo": titulo,
        "descripcion": descripcion,
        "visual": visual,
        "movimiento": movimiento,
        "objetivo": objetivo
    }


# ==========================================
# ESCENAS DEL CEREBRO
# ==========================================

def escenas_cerebro():

    return [

        crear_escena(
            "El cerebro humano",
            "Presentacion del cerebro humano y su importancia.",
            "corazon",
            "acercamiento",
            "Introducir el tema"
        ),

        crear_escena(
            "Partes del cerebro",
            "Exploracion de las principales regiones cerebrales.",
            "observacion",
            "desplazamiento",
            "Identificar sus regiones"
        ),

        crear_escena(
            "Como funciona",
            "Explicacion de la comunicacion entre neuronas.",
            "proceso",
            "movimiento",
            "Explicar su funcionamiento"
        ),

        crear_escena(
            "El cerebro y el cuerpo",
            "Relacion del cerebro con los sentidos y el movimiento.",
            "cierre",
            "acercamiento",
            "Concluir la explicacion"
        )

    ]


# ==========================================
# ESCENAS DEL CORAZON
# ==========================================

def escenas_corazon():

    return [

        crear_escena(
            "El corazon humano",
            "Presentacion del corazon y su funcion principal.",
            "corazon",
            "acercamiento",
            "Introducir el organo"
        ),

        crear_escena(
            "Partes del corazon",
            "Presentacion de sus cavidades y estructuras.",
            "observacion",
            "desplazamiento",
            "Identificar sus partes"
        ),

        crear_escena(
            "La circulacion sanguinea",
            "Explicacion del recorrido de la sangre.",
            "proceso",
            "movimiento",
            "Explicar la circulacion"
        ),

        crear_escena(
            "El latido cardiaco",
            "Explicacion del ciclo de contraccion y relajacion.",
            "cierre",
            "pulso",
            "Concluir la explicacion"
        )

    ]


# ==========================================
# ESCENAS DEL CUERPO HUMANO
# ==========================================

def escenas_cuerpo():

    return [

        crear_escena(
            "El cuerpo humano",
            "Introduccion a la organizacion del cuerpo.",
            "observacion",
            "acercamiento",
            "Introducir el cuerpo"
        ),

        crear_escena(
            "Los organos",
            "Presentacion de los organos principales.",
            "observacion",
            "desplazamiento",
            "Identificar organos"
        ),

        crear_escena(
            "Los sistemas",
            "Relacion entre los sistemas del organismo.",
            "proceso",
            "movimiento",
            "Explicar sus conexiones"
        ),

        crear_escena(
            "Un organismo conectado",
            "Resumen del funcionamiento coordinado del cuerpo.",
            "cierre",
            "acercamiento",
            "Concluir el tema"
        )

    ]


# ==========================================
# ESCENAS DEL SISTEMA SOLAR
# ==========================================

def escenas_sistema_solar():

    return [

        crear_escena(
            "Nuestro sistema solar",
            "Presentacion del Sol y los cuerpos que lo rodean.",
            "espacio",
            "acercamiento",
            "Introducir el sistema solar"
        ),

        crear_escena(
            "Los planetas",
            "Exploracion de los planetas y sus caracteristicas.",
            "planetas",
            "orbita",
            "Presentar los planetas"
        ),

        crear_escena(
            "El movimiento orbital",
            "Explicacion del movimiento de los planetas alrededor del Sol.",
            "planetas",
            "rotacion",
            "Explicar las orbitas"
        ),

        crear_escena(
            "Mas alla de los planetas",
            "Presentacion de otros cuerpos del sistema solar.",
            "estrellas",
            "alejamiento",
            "Ampliar la perspectiva"
        )

    ]


# ==========================================
# ESCENAS DE GALAXIAS
# ==========================================

def escenas_galaxias():

    return [

        crear_escena(
            "Las galaxias",
            "Presentacion de las enormes agrupaciones de estrellas.",
            "espacio",
            "acercamiento",
            "Introducir las galaxias"
        ),

        crear_escena(
            "La Via Lactea",
            "Exploracion de nuestra galaxia.",
            "estrellas",
            "rotacion",
            "Conocer nuestra galaxia"
        ),

        crear_escena(
            "Estrellas y sistemas",
            "Presentacion de estrellas y sus sistemas planetarios.",
            "estrellas",
            "movimiento",
            "Explicar sus componentes"
        ),

        crear_escena(
            "El universo profundo",
            "Observacion de galaxias a gran escala.",
            "espacio",
            "alejamiento",
            "Concluir la exploracion"
        )

    ]


# ==========================================
# ESCENAS DEL UNIVERSO
# ==========================================

def escenas_universo():

    return [

        crear_escena(
            "El universo",
            "Presentacion del espacio y sus grandes estructuras.",
            "espacio",
            "acercamiento",
            "Introducir el universo"
        ),

        crear_escena(
            "Las estrellas",
            "Exploracion de las estrellas y su importancia.",
            "estrellas",
            "movimiento",
            "Conocer las estrellas"
        ),

        crear_escena(
            "Los planetas",
            "Presentacion de los mundos que existen en el espacio.",
            "planetas",
            "orbita",
            "Explorar los planetas"
        ),

        crear_escena(
            "La inmensidad del espacio",
            "Panorama general de la inmensidad del universo.",
            "espacio",
            "alejamiento",
            "Concluir el tema"
        )

    ]


# ==========================================
# ESCENAS DE DINOSAURIOS
# ==========================================

def escenas_dinosaurios():

    return [

        crear_escena(
            "La era de los dinosaurios",
            "Introduccion al mundo prehistorico.",
            "dinosaurio",
            "acercamiento",
            "Introducir la era"
        ),

        crear_escena(
            "Tipos de dinosaurios",
            "Presentacion de diferentes grupos de dinosaurios.",
            "dinosaurio",
            "desplazamiento",
            "Identificar especies"
        ),

        crear_escena(
            "Su habitat",
            "Exploracion de los ambientes donde vivian.",
            "habitat",
            "movimiento",
            "Explicar su entorno"
        ),

        crear_escena(
            "Su historia",
            "Resumen de la vida y desaparicion de los dinosaurios no avianos.",
            "dinosaurio",
            "alejamiento",
            "Concluir la historia"
        )

    ]


# ==========================================
# ESCENAS DE ROMA ANTIGUA
# ==========================================

def escenas_roma():

    return [

        crear_escena(
            "La antigua Roma",
            "Introduccion a la civilizacion romana.",
            "historia",
            "acercamiento",
            "Introducir Roma"
        ),

        crear_escena(
            "La ciudad romana",
            "Presentacion de la arquitectura y los espacios urbanos.",
            "historia",
            "desplazamiento",
            "Conocer la ciudad"
        ),

        crear_escena(
            "La sociedad romana",
            "Exploracion de la organizacion social y la vida cotidiana.",
            "observacion",
            "movimiento",
            "Explicar la sociedad"
        ),

        crear_escena(
            "El legado de Roma",
            "Resumen de las aportaciones historicas romanas.",
            "historia",
            "alejamiento",
            "Concluir el tema"
        )

    ]


# ==========================================
# ESCENAS DE EGIPTO ANTIGUO
# ==========================================

def escenas_egipto():

    return [

        crear_escena(
            "El antiguo Egipto",
            "Introduccion a la civilizacion egipcia.",
            "historia",
            "acercamiento",
            "Introducir Egipto"
        ),

        crear_escena(
            "Los faraones",
            "Presentacion del poder y papel de los faraones.",
            "historia",
            "desplazamiento",
            "Conocer sus gobernantes"
        ),

        crear_escena(
            "Monumentos y construcciones",
            "Exploracion de las piramides y otros monumentos.",
            "historia",
            "acercamiento",
            "Conocer su arquitectura"
        ),

        crear_escena(
            "El legado egipcio",
            "Resumen de los aportes de esta civilizacion.",
            "historia",
            "alejamiento",
            "Concluir el tema"
        )

    ]


# ==========================================
# ESCENAS DE LA CIVILIZACION MAYA
# ==========================================

def escenas_mayas():

    return [

        crear_escena(
            "La civilizacion maya",
            "Introduccion al mundo maya.",
            "historia",
            "acercamiento",
            "Introducir la civilizacion"
        ),

        crear_escena(
            "Ciudades mayas",
            "Presentacion de sus ciudades y construcciones.",
            "historia",
            "desplazamiento",
            "Conocer sus ciudades"
        ),

        crear_escena(
            "Conocimientos mayas",
            "Exploracion de sus conocimientos matematicos y astronomicos.",
            "observacion",
            "movimiento",
            "Explicar sus conocimientos"
        ),

        crear_escena(
            "El legado maya",
            "Resumen de su legado cultural e historico.",
            "historia",
            "alejamiento",
            "Concluir el tema"
        )

    ]


# ==========================================
# ESCENAS GENERALES DE CIVILIZACIONES
# ==========================================

def escenas_civilizaciones():

    return [

        crear_escena(
            "Las civilizaciones antiguas",
            "Introduccion al desarrollo de las sociedades antiguas.",
            "historia",
            "acercamiento",
            "Introducir el tema"
        ),

        crear_escena(
            "Ciudades y sociedades",
            "Presentacion de la organizacion de las ciudades.",
            "historia",
            "desplazamiento",
            "Conocer sus sociedades"
        ),

        crear_escena(
            "Cultura y conocimientos",
            "Exploracion de los conocimientos y costumbres.",
            "observacion",
            "movimiento",
            "Explicar su cultura"
        ),

        crear_escena(
            "El legado historico",
            "Resumen de sus aportaciones a la humanidad.",
            "historia",
            "alejamiento",
            "Concluir el tema"
        )

    ]


# ==========================================
# ESCENAS GENERALES
# ==========================================

def escenas_generales(categoria):

    plantillas = {

        "naturaleza": [
            ("El mundo natural", "Presentacion de la naturaleza.", "naturaleza"),
            ("Los seres vivos", "Exploracion de los seres vivos.", "naturaleza"),
            ("Los ecosistemas", "Relacion entre organismos y ambiente.", "habitat"),
            ("El equilibrio natural", "Resumen de la importancia de la naturaleza.", "naturaleza")
        ],

        "oceano": [
            ("El oceano", "Presentacion del mundo submarino.", "oceano"),
            ("La vida marina", "Exploracion de los animales marinos.", "oceano"),
            ("Los ecosistemas marinos", "Observacion del ambiente submarino.", "oceano"),
            ("La importancia del oceano", "Resumen de su importancia.", "oceano")
        ],

        "tecnologia": [
            ("La tecnologia", "Introduccion al tema tecnologico.", "tecnologia"),
            ("Sus componentes", "Presentacion de sus componentes.", "observacion"),
            ("Como funciona", "Explicacion de su funcionamiento.", "proceso"),
            ("Su impacto", "Resumen de su impacto en la sociedad.", "tecnologia")
        ],

        "ciencia": [
            ("El descubrimiento", "Introduccion al tema cientifico.", "observacion"),
            ("La investigacion", "Presentacion de la observacion cientifica.", "observacion"),
            ("El proceso", "Explicacion de un proceso cientifico.", "proceso"),
            ("La conclusion", "Resumen del conocimiento obtenido.", "cierre")
        ],

        "general": [
            ("Introduccion", "Presentacion del tema principal.", "espacio"),
            ("Exploracion", "Desarrollo de las ideas principales.", "observacion"),
            ("Desarrollo", "Explicacion de los elementos importantes.", "proceso"),
            ("Conclusion", "Resumen de la informacion presentada.", "cierre")
        ]

    }

    datos = plantillas.get(
        categoria,
        plantillas["general"]
    )

    escenas = []

    movimientos = [
        "acercamiento",
        "desplazamiento",
        "movimiento",
        "alejamiento"
    ]

    objetivos = [
        "Introducir el tema",
        "Explorar sus componentes",
        "Explicar su funcionamiento",
        "Concluir el tema"
    ]

    for i, dato in enumerate(datos):

        escenas.append(
            crear_escena(
                dato[0],
                dato[1],
                dato[2],
                movimientos[i],
                objetivos[i]
            )
        )

    return escenas


# ==========================================
# OBTENER ESCENAS SEGUN EL SUBTEMA
# ==========================================

def obtener_escenas_categoria(tema, categoria):

    subtema = detectar_subtema(tema)

    funciones = {

        "cerebro": escenas_cerebro,
        "corazon": escenas_corazon,
        "cuerpo_humano": escenas_cuerpo,

        "sistema_solar": escenas_sistema_solar,
        "galaxias": escenas_galaxias,
        "universo": escenas_universo,

        "dinosaurios": escenas_dinosaurios,

        "roma_antigua": escenas_roma,
        "egipto_antiguo": escenas_egipto,
        "civilizacion_maya": escenas_mayas,
        "civilizaciones": escenas_civilizaciones

    }

    if subtema in funciones:
        return funciones[subtema]()

    return escenas_generales(categoria)


# ==========================================
# NUMERAR ESCENAS
# ==========================================

def crear_estructura(escenas):

    estructura = []

    for numero, escena in enumerate(escenas, start=1):

        nueva_escena = escena.copy()

        nueva_escena["numero"] = numero

        estructura.append(nueva_escena)

    return estructura


# ==========================================
# DISTRIBUIR DURACION
# ==========================================

def distribuir_duracion(escenas, duracion_total):

    cantidad = len(escenas)

    if cantidad == 0:
        return escenas

    duracion_base = duracion_total // cantidad

    restante = duracion_total % cantidad

    for i, escena in enumerate(escenas):

        duracion = duracion_base

        if i < restante:
            duracion += 1

        escena["duracion"] = duracion

    return escenas


# ==========================================
# CREAR PLAN DE PRODUCCION
# ==========================================

def crear_plan(tema, duracion):

    tema = tema.strip()

    if not tema:
        raise ValueError(
            "El tema no puede estar vacio."
        )

    try:
        duracion = int(duracion)

    except (ValueError, TypeError):
        raise ValueError(
            "La duracion debe ser un numero entero."
        )

    if duracion < 5 or duracion > 60:
        raise ValueError(
            "La duracion debe estar entre 5 y 60 segundos."
        )

    subtema = detectar_subtema(tema)

    categoria = obtener_categoria(subtema)

    escenas = obtener_escenas_categoria(
        tema,
        categoria
    )

    escenas = crear_estructura(escenas)

    escenas = distribuir_duracion(
        escenas,
        duracion
    )

    plan = {

        "version": VERSION,

        "motor": "ANIMAX STUDIO",

        "tema": tema,

        "categoria": categoria,

        "subtema": subtema,

        "duracion_total": duracion,

        "cantidad_escenas": len(escenas),

        "escenas": escenas

    }

    return plan


# ==========================================
# MOSTRAR PLAN
# ==========================================

def mostrar_plan(plan):

    print("\n")
    print("=" * 50)
    print("       ANIMAX STUDIO")
    print("  PLANIFICADOR DE ESCENAS")
    print("=" * 50)

    print("\nVersion:", plan["version"])

    print("Tema:", plan["tema"])

    print("Categoria:", plan["categoria"])

    print("Subtema:", plan["subtema"])

    print("Duracion:", plan["duracion_total"], "segundos")

    print("Cantidad de escenas:", plan["cantidad_escenas"])

    print("\n")
    print("-" * 50)

    for escena in plan["escenas"]:

        print("\nESCENA", escena["numero"])

        print("Titulo:", escena["titulo"])

        print("Descripcion:", escena["descripcion"])

        print("Objetivo:", escena["objetivo"])

        print("Visual:", escena["visual"])

        print("Movimiento:", escena["movimiento"])

        print("Duracion:", escena["duracion"], "segundos")

        print("-" * 50)

    print("\nPLANIFICACION COMPLETADA")
    print("=" * 50)


# ==========================================
# EJECUCION
# ==========================================

def main():

    print("\nANIMAX STUDIO - PLANIFICADOR 3.0")

    tema = input(
        "\nEscribe el tema del video: "
    )

    duracion = input(
        "Duracion del video (5-60 segundos): "
    )

    try:

        plan = crear_plan(
            tema,
            duracion
        )

        mostrar_plan(plan)

    except ValueError as error:

        print("\nERROR:", error)


if __name__ == "__main__":
    main()

