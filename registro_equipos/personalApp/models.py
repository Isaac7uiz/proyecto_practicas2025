from django.db import models

class Tecnico(models.Model):
    """Modelo para almacenar los técnicos asignados a reparaciones."""
    nombre = models.CharField(max_length=100, unique=True, verbose_name="Nombre del Técnico")
    # Agregué el campo teléfono al técnico, ya que estaba en tu modelo original.
    telefono = models.CharField(max_length=20, blank=True, null=True, unique=True, verbose_name="Número de Teléfono")

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Técnico"
        verbose_name_plural = "Técnicos"
