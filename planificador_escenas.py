
import re
import unicodedata

# ==========================================
# ANIMAX STUDIO
# PLANIFICADOR INTELIGENTE DE ESCENAS
# VERSION 3.1
# ==========================================

VERSION = "3.1"


# ==========================================
# NORMALIZAR TEXTO
# ==========================================

def normalizar_texto(texto):
    texto = texto.lower().strip()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(
        c for c in texto
        if unicodedata.category(c) != "Mn"
    )
    return re.sub(r"\s+", " ", texto)


def contiene(texto, palabras):
    return any(
        re.search(
            r"(?<!\w)" + re.escape(p) + r"(?!\w)",
            texto
        )
        for p in palabras
    )


# ==========================================
# IDENTIFICAR SUBTEMA
# ==========================================

def detectar_subtema(tema):
    texto = normalizar_texto(tema)

    grupos = [
        ("cerebro", ["cerebro", "mente humana", "neuronas"]),
        ("corazon", ["corazon", "latidos", "sistema circulatorio"]),
        ("pulmones", ["pulmones", "sistema respiratorio"]),
        ("cuerpo_humano", ["cuerpo humano", "anatomia humana", "organos"]),
        ("sistema_solar", ["sistema solar", "planetas"]),
        ("galaxias", ["galaxia", "galaxias", "via lactea"]),
        ("estrellas", ["estrellas", "estrella", "sol"]),
        ("universo", ["universo", "espacio", "astronomia"]),
        ("dinosaurios", [
            "tiranosaurio", "t rex", "tyrannosaurus",
            "velociraptor", "triceratops", "braquiosaurio",
            "dinosaurio", "dinosaurios", "prehistoria", "jurasico"
        ]),
        ("roma_antigua", [
            "roma antigua", "imperio romano", "antigua roma", "romanos"
        ]),
        ("egipto_antiguo", [
            "egipto antiguo", "antiguo egipto",
            "civilizacion egipcia", "faraones"
        ]),
        ("civilizacion_maya", [
            "mayas", "civilizacion maya", "cultura maya"
        ]),
        ("civilizaciones", [
            "civilizacion", "civilizaciones",
            "historia antigua", "imperio"
        ]),
        ("oceano", ["oceano", "oceanos", "mar", "submarino", "peces"]),
        ("naturaleza", [
            "naturaleza", "animales", "bosque", "plantas", "ecosistema"
        ]),
        ("tecnologia", [
            "inteligencia artificial", "robot", "robots",
            "computadora", "internet", "tecnologia"
        ]),
        ("ciencia", ["ciencia", "fisica", "quimica", "experimento", "energia"])
    ]

    for subtema, palabras in grupos:
        if contiene(texto, palabras):
            return subtema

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

def crear_escena(titulo, descripcion, visual, movimiento, objetivo):
    return {
        "titulo": titulo,
        "descripcion": descripcion,
        "visual": visual,
        "movimiento": movimiento,
        "objetivo": objetivo
    }


# ==========================================
# ESCENAS DE ANATOMIA
# ==========================================

def escenas_cerebro():
    return [
        crear_escena("El cerebro humano", "Presentacion del cerebro humano.", "cerebro", "acercamiento", "Introducir el tema"),
        crear_escena("Partes del cerebro", "Exploracion de las regiones cerebrales.", "cerebro", "desplazamiento", "Identificar sus regiones"),
        crear_escena("Como funciona", "Comunicacion entre neuronas.", "cerebro", "movimiento", "Explicar su funcionamiento"),
        crear_escena("El cerebro y el cuerpo", "Relacion con los sentidos y el movimiento.", "cerebro", "acercamiento", "Concluir la explicacion")
    ]


def escenas_corazon():
    return [
        crear_escena("El corazon humano", "Presentacion del corazon.", "corazon", "acercamiento", "Introducir el organo"),
        crear_escena("Partes del corazon", "Exploracion de sus cavidades.", "corazon", "desplazamiento", "Identificar sus partes"),
        crear_escena("La circulacion sanguinea", "Recorrido de la sangre.", "corazon", "movimiento", "Explicar la circulacion"),
        crear_escena("El latido cardiaco", "Contraccion y relajacion del corazon.", "corazon", "pulso", "Concluir la explicacion")
    ]


def escenas_pulmones():
    return [
        crear_escena("Los pulmones", "Presentacion del sistema respiratorio.", "pulmones", "acercamiento", "Introducir el tema"),
        crear_escena("Partes de los pulmones", "Exploracion de sus estructuras.", "pulmones", "desplazamiento", "Identificar sus partes"),
        crear_escena("La respiracion", "Entrada y salida del aire.", "pulmones", "movimiento", "Explicar la respiracion"),
        crear_escena("El intercambio de gases", "Funcion de los pulmones en el organismo.", "pulmones", "acercamiento", "Concluir el tema")
    ]


def escenas_cuerpo():
    return [
        crear_escena("El cuerpo humano", "Organizacion general del cuerpo.", "cuerpo_humano", "acercamiento", "Introducir el cuerpo"),
        crear_escena("Los organos", "Presentacion de los organos principales.", "cuerpo_humano", "desplazamiento", "Identificar organos"),
        crear_escena("Los sistemas", "Relacion entre los sistemas corporales.", "cuerpo_humano", "movimiento", "Explicar sus conexiones"),
        crear_escena("Un organismo conectado", "Funcion coordinada del cuerpo.", "cuerpo_humano", "acercamiento", "Concluir el tema")
    ]


# ==========================================
# ESCENAS DEL UNIVERSO
# ==========================================

def escenas_sistema_solar():
    return [
        crear_escena("Nuestro sistema solar", "Presentacion del Sol y sus cuerpos.", "espacio", "acercamiento", "Introducir el sistema solar"),
        crear_escena("Los planetas", "Exploracion de los planetas.", "planetas", "orbita", "Presentar los planetas"),
        crear_escena("El movimiento orbital", "Movimiento de los planetas alrededor del Sol.", "planetas", "rotacion", "Explicar las orbitas"),
        crear_escena("Mas alla de los planetas", "Otros cuerpos del sistema solar.", "planetas", "alejamiento", "Ampliar la perspectiva")
    ]


def escenas_galaxias():
    return [
        crear_escena("Las galaxias", "Presentacion de las agrupaciones de estrellas.", "galaxias", "acercamiento", "Introducir las galaxias"),
        crear_escena("La Via Lactea", "Exploracion de nuestra galaxia.", "galaxias", "rotacion", "Conocer nuestra galaxia"),
        crear_escena("Estrellas y sistemas", "Estrellas y sistemas planetarios.", "estrellas", "movimiento", "Explicar sus componentes"),
        crear_escena("El universo profundo", "Panorama de galaxias lejanas.", "galaxias", "alejamiento", "Concluir la exploracion")
    ]


def escenas_universo():
    return [
        crear_escena("El universo", "Presentacion del espacio.", "espacio", "acercamiento", "Introducir el universo"),
        crear_escena("Las estrellas", "Exploracion de las estrellas.", "estrellas", "movimiento", "Conocer las estrellas"),
        crear_escena("Los planetas", "Presentacion de los mundos del espacio.", "planetas", "orbita", "Explorar los planetas"),
        crear_escena("La inmensidad del espacio", "Panorama general del universo.", "espacio", "alejamiento", "Concluir el tema")
    ]


# ==========================================
# ESCENAS DE DINOSAURIOS
# ==========================================

def escenas_dinosaurios():
    return [
        crear_escena("La era de los dinosaurios", "Introduccion al mundo prehistorico.", "dinosaurio", "acercamiento", "Introducir la era"),
        crear_escena("Tipos de dinosaurios", "Presentacion de diferentes dinosaurios.", "dinosaurio", "desplazamiento", "Identificar especies"),
        crear_escena("Su habitat", "Ambientes donde vivian.", "habitat", "movimiento", "Explicar su entorno"),
        crear_escena("Su historia", "Historia de los dinosaurios.", "dinosaurio", "alejamiento", "Concluir la historia")
    ]


# ==========================================
# ESCENAS DE CIVILIZACIONES
# ==========================================

def escenas_roma():
    return [
        crear_escena("La antigua Roma", "Introduccion a la civilizacion romana.", "historia", "acercamiento", "Introducir Roma"),
        crear_escena("La ciudad romana", "Arquitectura y espacios urbanos.", "historia", "desplazamiento", "Conocer la ciudad"),
        crear_escena("La sociedad romana", "Organizacion social y vida cotidiana.", "historia", "movimiento", "Explicar la sociedad"),
        crear_escena("El legado de Roma", "Aportaciones historicas romanas.", "historia", "alejamiento", "Concluir el tema")
    ]


def escenas_egipto():
    return [
        crear_escena("El antiguo Egipto", "Introduccion a la civilizacion egipcia.", "egipto", "acercamiento", "Introducir Egipto"),
        crear_escena("Los faraones", "Poder y papel de los faraones.", "egipto", "desplazamiento", "Conocer sus gobernantes"),
        crear_escena("Las piramides", "Monumentos y construcciones egipcias.", "egipto", "acercamiento", "Conocer su arquitectura"),
        crear_escena("El legado egipcio", "Aportes de esta civilizacion.", "egipto", "alejamiento", "Concluir el tema")
    ]


def escenas_mayas():
    return [
        crear_escena("La civilizacion maya", "Introduccion al mundo maya.", "maya", "acercamiento", "Introducir la civilizacion"),
        crear_escena("Ciudades mayas", "Ciudades y construcciones.", "maya", "desplazamiento", "Conocer sus ciudades"),
        crear_escena("Conocimientos mayas", "Conocimientos matematicos y astronomicos.", "maya", "movimiento", "Explicar sus conocimientos"),
        crear_escena("El legado maya", "Legado cultural e historico.", "maya", "alejamiento", "Concluir el tema")
    ]


def escenas_civilizaciones():
    return [
        crear_escena("Las civilizaciones antiguas", "Desarrollo de las sociedades antiguas.", "historia", "acercamiento", "Introducir el tema"),
        crear_escena("Ciudades y sociedades", "Organizacion de las ciudades.", "historia", "desplazamiento", "Conocer sus sociedades"),
        crear_escena("Cultura y conocimientos", "Conocimientos y costumbres.", "historia", "movimiento", "Explicar su cultura"),
        crear_escena("El legado historico", "Aportaciones a la humanidad.", "historia", "alejamiento", "Concluir el tema")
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
            ("El equilibrio natural", "Importancia de la naturaleza.", "naturaleza")
        ],

        "oceano": [
            ("El oceano", "Presentacion del mundo submarino.", "oceano"),
            ("La vida marina", "Animales marinos.", "oceano"),
            ("Los ecosistemas marinos", "Ambiente submarino.", "oceano"),
            ("La importancia del oceano", "Importancia de los oceanos.", "oceano")
        ],

        "tecnologia": [
            ("La tecnologia", "Introduccion al tema tecnologico.", "tecnologia"),
            ("Sus componentes", "Presentacion de sus componentes.", "tecnologia"),
            ("Como funciona", "Explicacion de su funcionamiento.", "tecnologia"),
            ("Su impacto", "Impacto en la sociedad.", "tecnologia")
        ],

        "ciencia": [
            ("El descubrimiento", "Introduccion al tema cientifico.", "observacion"),
            ("La investigacion", "Observacion cientifica.", "observacion"),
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

    datos = plantillas.get(categoria, plantillas["general"])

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

    return [
        crear_escena(
            dato[0],
            dato[1],
            dato[2],
            movimientos[i],
            objetivos[i]
        )
        for i, dato in enumerate(datos)
    ]


# ==========================================
# OBTENER ESCENAS SEGUN EL SUBTEMA
# ==========================================

def obtener_escenas_categoria(tema, categoria):

    subtema = detectar_subtema(tema)

    funciones = {
        "cerebro": escenas_cerebro,
        "corazon": escenas_corazon,
        "pulmones": escenas_pulmones,
        "cuerpo_humano": escenas_cuerpo,

        "sistema_solar": escenas_sistema_solar,
        "galaxias": escenas_galaxias,
        "estrellas": escenas_universo,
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
        raise ValueError("El tema no puede estar vacio.")

    try:
        duracion = int(duracion)
    except (ValueError, TypeError):
        raise ValueError("La duracion debe ser un numero entero.")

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
    escenas = distribuir_duracion(escenas, duracion)

    return {
        "version": VERSION,
        "motor": "ANIMAX STUDIO",
        "tema": tema,
        "categoria": categoria,
        "subtema": subtema,
        "duracion_total": duracion,
        "cantidad_escenas": len(escenas),
        "escenas": escenas
    }


# ==========================================
# MOSTRAR PLAN
# ==========================================

def mostrar_plan(plan):

    print("\n" + "=" * 50)
    print("       ANIMAX STUDIO")
    print("  PLANIFICADOR DE ESCENAS")
    print("=" * 50)

    print("\nVersion:", plan["version"])
    print("Tema:", plan["tema"])
    print("Categoria:", plan["categoria"])
    print("Subtema:", plan["subtema"])
    print("Duracion:", plan["duracion_total"], "segundos")
    print("Cantidad de escenas:", plan["cantidad_escenas"])

    print("\n" + "-" * 50)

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

    print("\nANIMAX STUDIO - PLANIFICADOR 3.1")

    tema = input("\nEscribe el tema del video: ")

    duracion = input(
        "Duracion del video (5-60 segundos): "
    )

    try:
        plan = crear_plan(tema, duracion)
        mostrar_plan(plan)

    except ValueError as error:
        print("\nERROR:", error)


if __name__ == "__main__":
    main()
