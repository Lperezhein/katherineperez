from django.contrib import admin
from .models import Actividad, ImagenActividad, Propuesta

# Esta clase permite agregar imágenes directamente cuando creas o editas una Actividad.
class ImagenActividadInline(admin.TabularInline):
    model = ImagenActividad
    extra = 3  # Muestra 3 campos para subir imágenes por defecto.
    fields = ('imagen', 'descripcion')
    verbose_name = "Imagen de la galería"
    verbose_name_plural = "Imágenes de la galería"

# Personaliza cómo se muestra el modelo Actividad en el admin.
@admin.register(Actividad)
class ActividadAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha', 'lugar')
    list_filter = ('fecha',)
    inlines = [ImagenActividadInline]

# Personaliza cómo se muestra el modelo Propuesta en el admin.
@admin.register(Propuesta)
class PropuestaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'orden')
    list_editable = ('orden',)