import bpy
import math
import os

# =====================================
# ANIMAX STUDIO - PRIMER RENDER 3D
# =====================================

# Preparar carpeta de salida
os.makedirs("videos", exist_ok=True)

# Limpiar escena
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Motor de render
scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE_NEXT'
scene.eevee.taa_render_samples = 64

# Resolución horizontal
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.fps = 24

# Fondo
scene.world.color = (0.005, 0.008, 0.02)

# Material del corazón (prototipo)
mat = bpy.data.materials.new("Rojo_Corazon")
mat.diffuse_color = (0.65, 0.015, 0.045, 1)

# Crear cuerpo principal
bpy.ops.mesh.primitive_uv_sphere_add(
    segments=64,
    ring_count=48,
    location=(0, 0, 0)
)

corazon = bpy.context.object
corazon.name = "Corazon_3D"
corazon.scale = (1.0, 0.85, 1.15)

bpy.ops.object.shade_smooth()
corazon.data.materials.append(mat)

# Cámara
bpy.ops.object.camera_add(location=(0, -6, 0))
camera = bpy.context.object
camera.name = "Camara_ANIMAX"
camera.data.lens = 50
camera.rotation_euler = (math.radians(90), 0, 0)
scene.camera = camera

# Luz principal
bpy.ops.object.light_add(
    type='AREA',
    location=(0, -3, 3)
)

luz = bpy.context.object
luz.data.energy = 500
luz.data.shape = 'DISK'
luz.data.size = 5

# Luz azul lateral
bpy.ops.object.light_add(
    type='AREA',
    location=(3, 1, 1)
)

luz_azul = bpy.context.object
luz_azul.data.energy = 350
luz_azul.data.color = (0.05, 0.3, 1)
luz_azul.data.size = 4

# Guardar imagen en videos
ruta_imagen = os.path.abspath(
    "videos/animax_prueba.png"
)

scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = ruta_imagen

# Renderizar
bpy.ops.render.render(write_still=True)

# Comprobar resultado
if not os.path.exists(ruta_imagen):
    raise FileNotFoundError(
        "ANIMAX: No se encontró la imagen renderizada"
    )

print("ANIMAX STUDIO: RENDER COMPLETADO")
print("Imagen guardada en:", ruta_imagen)
print("Tamaño:", os.path.getsize(ruta_imagen), "bytes")
