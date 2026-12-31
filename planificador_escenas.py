
import re
import unicodedata

# ==========================================
# ANIMAX STUDIO
# PLANIFICADOR INTELIGENTE DE ESCENAS
# VERSION 5.0
# ==========================================

VERSION = "5.0"

TIPOS_PRODUCCION = (
    "animacion_2d",
    "animacion_3d",
    "documental",
    "educativo",
    "imagen"
)


# ==========================================
# NORMALIZAR TEXTO
# ==========================================

def normalizar_texto(texto):

    texto = str(texto).lower().strip()

    texto = unicodedata.normalize("NFD", texto)

    texto = "".join(
        c for c in texto
        if unicodedata.category(c) != "Mn"
    )

    return re.sub(r"\s+", " ", texto)


def contiene(texto, palabras):

    return any(
        re.search(
            r"(?<!\w)" + re.escape(normalizar_texto(p)) + r"(?!\w)",
            texto
        )
        for p in palabras
    )


# ==========================================
# IDENTIFICAR TIPO DE PRODUCCION
# ==========================================

def detectar_tipo_produccion(tema):

    texto = normalizar_texto(tema)

    tipos = [
        ("documental", [
            "documental", "reportaje", "historia real",
            "documental sobre"
        ]),

        ("animacion_2d", [
            "animacion 2d", "video animado",
            "dibujo animado", "animacion"
        ]),

        ("animacion_3d", [
            "animacion 3d", "video 3d",
            "modelo 3d", "render 3d"
        ]),

        ("educativo", [
            "educativo", "explicacion", "explica",
            "aprende", "como funciona", "que es"
        ]),

        ("imagen", [
            "crear imagen", "generar imagen",
            "ilustracion", "imagen de"
        ])
    ]

    for tipo, palabras in tipos:

        if contiene(texto, palabras):
            return tipo

    return "educativo"


# ==========================================
# VALIDAR TIPO DE PRODUCCION
# ==========================================

def validar_tipo_produccion(tipo):

    if tipo is None or str(tipo).strip() == "":
        return None

    tipo = normalizar_texto(tipo)

    if tipo not in TIPOS_PRODUCCION:
        raise ValueError(
            "Tipo de produccion no valido: " + tipo
        )

    return tipo


# ==========================================
# DETECTAR SUBTEMA
# ==========================================

GRUPOS_TEMATICOS = [

    ("cerebro", [
        "cerebro", "neuronas", "mente humana",
        "sistema nervioso"
    ]),

    ("corazon", [
        "corazon", "latidos", "sistema circulatorio"
    ]),

    ("pulmones", [
        "pulmones", "respiracion", "sistema respiratorio"
    ]),

    ("cuerpo_humano", [
        "cuerpo humano", "anatomia", "organos",
        "organismo humano"
    ]),

    ("sistema_solar", [
        "sistema solar", "planetas", "saturno",
        "jupiter", "marte", "venus", "mercurio",
        "neptuno", "urano"
    ]),

    ("galaxias", [
        "galaxia", "galaxias", "via lactea"
    ]),

    ("estrellas", [
        "estrellas", "estrella", "sol"
    ]),

    ("universo", [
        "universo", "espacio", "astronomia",
        "agujeros negros", "agujero negro"
    ]),

    ("dinosaurios", [
        "dinosaurio", "dinosaurios", "t rex",
        "tiranosaurio", "velociraptor",
        "triceratops", "jurasico", "prehistoria"
    ]),

    ("volcanes", [
        "volcan", "volcanes", "erupcion volcanica"
    ]),

    ("oceano", [
        "oceano", "oceanos", "mar", "submarino",
        "peces", "vida marina"
    ]),

    ("naturaleza", [
        "naturaleza", "animales", "bosque",
        "plantas", "ecosistema", "selva",
        "medio ambiente", "vida salvaje"
    ]),

    ("tecnologia", [
        "tecnologia", "inteligencia artificial",
        "robot", "robots", "computadora",
        "internet", "programacion"
    ]),

    ("egipto_antiguo", [
        "egipto", "faraones", "piramides",
        "civilizacion egipcia"
    ]),

    ("civilizacion_maya", [
        "mayas", "maya", "civilizacion maya",
        "cultura maya"
    ]),

    ("roma_antigua", [
        "roma antigua", "imperio romano",
        "antigua roma", "romanos"
    ]),

    ("historia", [
        "historia", "civilizacion",
        "civilizaciones", "imperio",
        "edad media", "antiguedad"
    ]),

    ("ciencia", [
        "ciencia", "fisica", "quimica",
        "experimento", "energia",
        "electricidad", "materia"
    ])
]


def detectar_subtema(tema):

    texto = normalizar_texto(tema)

    for subtema, palabras in GRUPOS_TEMATICOS:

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

        "volcanes": "naturaleza",
        "oceano": "oceano",
        "naturaleza": "naturaleza",

        "tecnologia": "tecnologia",

        "egipto_antiguo": "historia",
        "civilizacion_maya": "historia",
        "roma_antigua": "historia",
        "historia": "historia",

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
# PLANTILLAS DE ESCENAS
# ==========================================

PLANTILLAS = {

    "cerebro": [
        ("El cerebro humano", "Presentacion del cerebro.", "cerebro"),
        ("Sus regiones", "Exploracion de las regiones cerebrales.", "cerebro"),
        ("La comunicacion neuronal", "Actividad de las neuronas.", "cerebro"),
        ("Su relacion con el cuerpo", "Funciones del cerebro.", "cerebro")
    ],

    "corazon": [
        ("El corazon humano", "Presentacion del organo.", "corazon"),
        ("Sus cavidades", "Exploracion de sus partes.", "corazon"),
        ("La circulacion", "Recorrido de la sangre.", "corazon"),
        ("El latido cardiaco", "Funcion del corazon.", "corazon")
    ],

    "pulmones": [
        ("Los pulmones", "Presentacion del sistema respiratorio.", "pulmones"),
        ("Sus estructuras", "Exploracion de los pulmones.", "pulmones"),
        ("La respiracion", "Entrada y salida del aire.", "pulmones"),
        ("El intercambio de gases", "Funcion respiratoria.", "pulmones")
    ],

    "cuerpo_humano": [
        ("El cuerpo humano", "Organizacion del organismo.", "cuerpo_humano"),
        ("Los organos", "Presentacion de los organos.", "cuerpo_humano"),
        ("Los sistemas", "Relacion entre los sistemas.", "cuerpo_humano"),
        ("Un organismo conectado", "Funcion del cuerpo.", "cuerpo_humano")
    ],

    "sistema_solar": [
        ("Nuestro sistema solar", "Presentacion del sistema solar.", "espacio"),
        ("Los planetas", "Exploracion de los planetas.", "planetas"),
        ("Las orbitas", "Movimiento de los planetas.", "planetas"),
        ("Mas alla de los planetas", "Otros cuerpos celestes.", "planetas")
    ],

    "galaxias": [
        ("Las galaxias", "Presentacion de las galaxias.", "galaxias"),
        ("La Via Lactea", "Nuestra galaxia.", "galaxias"),
        ("Las estrellas", "Estrellas y sistemas.", "estrellas"),
        ("El universo profundo", "Galaxias lejanas.", "galaxias")
    ],

    "estrellas": [
        ("Las estrellas", "Presentacion de las estrellas.", "estrellas"),
        ("Como nacen", "Formacion estelar.", "estrellas"),
        ("Su energia", "Actividad de las estrellas.", "estrellas"),
        ("El universo estelar", "Panorama del espacio.", "espacio")
    ],

    "universo": [
        ("El universo", "Presentacion del espacio.", "espacio"),
        ("Las estrellas", "Exploracion estelar.", "estrellas"),
        ("Los planetas", "Mundos del espacio.", "planetas"),
        ("La inmensidad del universo", "Panorama espacial.", "espacio")
    ],

    "dinosaurios": [
        ("La era de los dinosaurios", "Mundo prehistorico.", "dinosaurio"),
        ("Las especies", "Diferentes dinosaurios.", "dinosaurio"),
        ("Su habitat", "Ambientes prehistoricos.", "habitat"),
        ("Su historia", "Historia de los dinosaurios.", "dinosaurio")
    ],

    "volcanes": [
        ("El mundo de los volcanes", "Presentacion de los volcanes.", "naturaleza"),
        ("El interior de la Tierra", "Estructura y procesos terrestres.", "naturaleza"),
        ("La actividad volcanica", "Procesos geologicos.", "naturaleza"),
        ("Los volcanes en el planeta", "Importancia de los volcanes.", "naturaleza")
    ],

    "oceano": [
        ("El oceano", "Presentacion del mundo submarino.", "oceano"),
        ("La vida marina", "Animales marinos.", "oceano"),
        ("Los ecosistemas marinos", "Ambiente submarino.", "oceano"),
        ("La importancia del oceano", "Importancia de los oceanos.", "oceano")
    ],

    "naturaleza": [
        ("El mundo natural", "Presentacion de la naturaleza.", "naturaleza"),
        ("Los seres vivos", "Exploracion de los seres vivos.", "naturaleza"),
        ("Los ecosistemas", "Relacion entre organismos y ambiente.", "habitat"),
        ("El equilibrio natural", "Importancia de la naturaleza.", "naturaleza")
    ],

    "tecnologia": [
        ("La tecnologia", "Introduccion al tema.", "tecnologia"),
        ("Sus componentes", "Presentacion de sus componentes.", "tecnologia"),
        ("Como funciona", "Explicacion de su funcionamiento.", "tecnologia"),
        ("Su impacto", "Impacto en la sociedad.", "tecnologia")
    ],

    "egipto_antiguo": [
        ("El antiguo Egipto", "Introduccion a la civilizacion.", "egipto"),
        ("Los faraones", "Gobernantes egipcios.", "egipto"),
        ("Las piramides", "Arquitectura egipcia.", "egipto"),
        ("El legado egipcio", "Aportes historicos.", "egipto")
    ],

    "civilizacion_maya": [
        ("La civilizacion maya", "Introduccion al mundo maya.", "maya"),
        ("Las ciudades mayas", "Ciudades y construcciones.", "maya"),
        ("Sus conocimientos", "Matematicas y astronomia.", "maya"),
        ("El legado maya", "Legado cultural.", "maya")
    ],

    "roma_antigua": [
        ("La antigua Roma", "Introduccion a Roma.", "historia"),
        ("La ciudad romana", "Arquitectura y urbanismo.", "historia"),
        ("La sociedad romana", "Vida y organizacion social.", "historia"),
        ("El legado de Roma", "Aportaciones historicas.", "historia")
    ],

    "historia": [
        ("El contexto historico", "Presentacion del periodo.", "historia"),
        ("Las sociedades", "Organizacion de las sociedades.", "historia"),
        ("Los acontecimientos", "Desarrollo historico.", "historia"),
        ("El legado historico", "Consecuencias y aportaciones.", "historia")
    ],

    "ciencia": [
        ("El descubrimiento", "Introduccion cientifica.", "observacion"),
        ("La investigacion", "Observacion y estudio.", "observacion"),
        ("El proceso", "Explicacion cientifica.", "proceso"),
        ("La conclusion", "Resumen del conocimiento.", "cierre")
    ],

    "general": [
        ("Introduccion", "Presentacion del tema principal.", "espacio"),
        ("Exploracion", "Desarrollo de las ideas principales.", "observacion"),
        ("Desarrollo", "Explicacion de elementos importantes.", "proceso"),
        ("Conclusion", "Resumen de la informacion.", "cierre")
    ]
}


# ==========================================
# MOVIMIENTOS DE CAMARA
# ==========================================

MOVIMIENTOS = [
    "acercamiento",
    "desplazamiento",
    "movimiento",
    "alejamiento"
]


OBJETIVOS = [
    "Introducir el tema",
    "Explorar sus componentes",
    "Explicar su funcionamiento",
    "Concluir el tema"
]


# ==========================================
# OBTENER ESCENAS
# ==========================================

def obtener_escenas_categoria(tema, categoria):

    subtema = detectar_subtema(tema)

    datos = PLANTILLAS.get(
        subtema,
        PLANTILLAS["general"]
    )

    escenas = []

    for i, dato in enumerate(datos):

        escenas.append(
            crear_escena(
                dato[0],
                dato[1],
                dato[2],
                MOVIMIENTOS[i],
                OBJETIVOS[i]
            )
        )

    return escenas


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

def crear_plan(tema, duracion, tipo_produccion=None):

    tema = str(tema).strip()

    if not tema:
        raise ValueError("El tema no puede estar vacio.")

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

    tipo_produccion = validar_tipo_produccion(
        tipo_produccion
    )

    if tipo_produccion is None:
        tipo_produccion = detectar_tipo_produccion(tema)

    escenas = obtener_escenas_categoria(
        tema,
        categoria
    )

    escenas = crear_estructura(escenas)

    escenas = distribuir_duracion(
        escenas,
        duracion
    )

    return {

        "version": VERSION,

        "motor": "ANIMAX STUDIO",

        "tema": tema,

        "categoria": categoria,

        "subtema": subtema,

        "tipo_produccion": tipo_produccion,

        "duracion_total": duracion,

        "cantidad_escenas": len(escenas),

        "escenas": escenas
    }


# ==========================================
# MOSTRAR PLAN
# ==========================================

def mostrar_plan(plan):

    print("\n" + "=" * 55)

    print("             ANIMAX STUDIO")

    print("       PLANIFICADOR INTELIGENTE 5.0")

    print("=" * 55)

    print("\nVersion:", plan["version"])

    print("Tema:", plan["tema"])

    print("Categoria:", plan["categoria"])

    print("Subtema:", plan["subtema"])

    print("Produccion:", plan["tipo_produccion"])

    print("Duracion:", plan["duracion_total"], "segundos")

    print("Cantidad de escenas:", plan["cantidad_escenas"])

    print("\n" + "-" * 55)

    for escena in plan["escenas"]:

        print("\nESCENA", escena["numero"])

        print("Titulo:", escena["titulo"])

        print("Descripcion:", escena["descripcion"])

        print("Objetivo:", escena["objetivo"])

        print("Visual:", escena["visual"])

        print("Movimiento:", escena["movimiento"])

        print("Duracion:", escena["duracion"], "segundos")

        print("-" * 55)

    print("\nPLANIFICACION COMPLETADA")

    print("=" * 55)


# ==========================================
# EJECUCION
# ==========================================

def main():

    print("\nANIMAX STUDIO - PLANIFICADOR 5.0")

    tema = input(
        "\nDescribe el video que quieres crear: "
    )

    duracion = input(
        "Duracion del video (5-60 segundos): "
    )

    tipo = input(
        "Tipo de produccion (deja vacio para automatico): "
    )

    try:

        plan = crear_plan(
            tema,
            duracion,
            tipo or None
        )

        mostrar_plan(plan)

    except ValueError as error:

        print("\nERROR:", error)


if __name__ == "__main__":

    main()
