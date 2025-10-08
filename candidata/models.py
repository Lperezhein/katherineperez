from django.db import models
from ckeditor.fields import RichTextField

class Actividad(models.Model):
    titulo = models.CharField(max_length=200, verbose_name="Título")
    descripcion = RichTextField(verbose_name="Descripción de la actividad")
    fecha = models.DateField(verbose_name="Fecha de la actividad")
    lugar = models.CharField(max_length=200, blank=True, null=True, verbose_name="Lugar (opcional)")
    imagen_principal = models.ImageField(
        upload_to='actividades/principales/', 
        help_text="Imagen que se mostrará en el listado de actividades.",
        verbose_name="Imagen Principal"
    )

    class Meta:
        verbose_name = "Actividad"
        verbose_name_plural = "Actividades"
        ordering = ['-fecha']  # Ordena las actividades de la más reciente a la más antigua

    def __str__(self):
        return self.titulo

class ImagenActividad(models.Model):
    actividad = models.ForeignKey(Actividad, on_delete=models.CASCADE, related_name='imagenes', verbose_name="Actividad asociada")
    imagen = models.ImageField(upload_to='actividades/galeria/', verbose_name="Imagen")
    descripcion = models.CharField(max_length=255, blank=True, null=True, verbose_name="Pie de foto (opcional)")

    class Meta:
        verbose_name = "Imagen de Galería"
        verbose_name_plural = "Imágenes de Galería"

    def __str__(self):
        return f"Imagen para la actividad: {self.actividad.titulo}"

class Propuesta(models.Model):
    titulo = models.CharField(max_length=255, verbose_name="Título de la Propuesta")
    descripcion = RichTextField(verbose_name="Descripción detallada")
    orden = models.PositiveIntegerField(default=0, help_text="Usado para ordenar las propuestas. Menor número aparece primero.")

    class Meta:
        verbose_name = "Propuesta"
        verbose_name_plural = "Propuestas"
        ordering = ['orden', 'titulo']

    def __str__(self):
        return self.titulo
