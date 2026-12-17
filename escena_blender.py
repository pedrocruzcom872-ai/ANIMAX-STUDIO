
import bpy
import math

# =====================================
# ANIMAX STUDIO - PRIMERA ESCENA 3D
# =====================================

# Limpiar escena
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Motor de render
bpy.context.scene.render.engine = 'BLENDER_EEVEE_NEXT'
bpy.context.scene.eevee.taa_render_samples = 64

# Resolución horizontal
scene = bpy.context.scene
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.fps = 24

# Fondo oscuro
scene.world.color = (0.005, 0.008, 0.02)

# Material del corazón (prototipo esférico)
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

# Iluminación principal
bpy.ops.object.light_add(
    type='AREA',
    location=(0, -3, 3)
)
luz = bpy.context.object
luz.data.energy = 500
luz.data.shape = 'DISK'
luz.data.size = 5

# Iluminación azul lateral
bpy.ops.object.light_add(
    type='AREA',
    location=(3, 1, 1)
)
luz_azul = bpy.context.object
luz_azul.data.energy = 350
luz_azul.data.color = (0.05, 0.3, 1)
luz_azul.data.size = 4

# Configurar salida
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = "/tmp/animax_prueba.png"

# Renderizar
bpy.ops.render.render(write_still=True)

print("ANIMAX STUDIO: ESCENA 3D COMPLETADA")
