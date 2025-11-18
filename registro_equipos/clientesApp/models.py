from django.db import models

class Cliente(models.Model):
    """Modelo para almacenar la información de los clientes."""
    # id (PK) se crea automáticamente por Django (no se necesita declarar)
    nombre = models.CharField(max_length=150, verbose_name="Nombre Completo")
    # El teléfono se ajusta a 20 caracteres por si incluye códigos de país.
    telefono = models.CharField(max_length=20, unique=True, verbose_name="Número de Teléfono")
    
    # Campo opcional 'direccion'
    direccion = models.CharField(
        max_length=150, 
        blank=True, 
        null=True,
        verbose_name="Dirección Cliente"
    )

    def __str__(self):
        # Muestra el nombre del cliente cuando se referencia el objeto
        return self.nombre

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
