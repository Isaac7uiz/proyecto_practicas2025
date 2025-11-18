from django.db import models
from django.utils import timezone
import uuid

# IMPORTACIONES CLAVE: Enlazar los modelos de las otras aplicaciones
from clientesApp.models import Cliente
from personalApp.models import Tecnico

# Opciones para los campos ChoiceField
NIVEL_TINTA_CHOICES = [
    ('ALTO', 'Alto'),
    ('MEDIO', 'Medio'),
    ('BAJO', 'Bajo'),
    ('VACIO', 'Vacío'),
]

TIPO_EQUIPO_CHOICES = [
    ('LAPTOP', 'Laptop'),
    ('IMPRESORA', 'Impresora'),
    ('ESCRITORIO', 'Escritorio'),
    ('OTRO', 'Otro'),
]

# 1. TABLA PRINCIPAL (CASO)

class Caso(models.Model):
    """Modelo central que registra una solicitud de soporte (un caso)."""
    
    # Relaciones Uno a Muchos (1:N) con modelos externos
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, verbose_name="Cliente")
    tecnico_asignado = models.ForeignKey(Tecnico, on_delete=models.PROTECT, verbose_name="Técnico Asignado")

    # Campo numero_caso que se genera al guardar el objeto
    numero_caso = models.CharField(
        max_length=10,
        unique=True,
        editable=False,
        verbose_name="Número de Caso" 
    )

    # Campos requeridos en la recepción
    fecha_recepcion = models.DateTimeField(default=timezone.now, verbose_name="Fecha de Recepción")
    fecha_entrega = models.DateTimeField(blank=True, null=True, verbose_name="Fecha de Entrega")
    nombre_quien_recoge = models.CharField(max_length=150, blank=True, null=True, verbose_name="Nombre de Quién Recoge")

    # Campos de trabajo del técnico
    diagnostico_tecnico = models.TextField(verbose_name="Diagnóstico del Técnico", help_text="Comentario del diagnóstico inicial.")
    solucion_aplicada = models.TextField(blank=True, null=True, verbose_name="Solución Aplicada", help_text="Detalle de la reparación o solución.")

    def save(self, *args, **kwargs):
        """Genera un número de caso único (basado en UUID) si es un nuevo registro."""
        if not self.numero_caso:
            # Genera un código único y corto (ej. 8 caracteres alfanuméricos)
            self.numero_caso = str(uuid.uuid4())[:8].upper()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Caso N° {self.numero_caso} - Cliente: {self.cliente.nombre}"
    
    class Meta:
        verbose_name = "Caso de Soporte"
        verbose_name_plural = "Casos de Soporte"
        ordering = ['-fecha_recepcion'] 


# 2. TABLAS DE EQUIPO Y DETALLES (Relaciones Uno a Uno)

class Equipo(models.Model):
    """Modelo base para el equipo ingresado, con relación Uno a Uno con Caso."""
    # Relación Uno a Uno (1:1) con Caso. 
    caso = models.OneToOneField(Caso, on_delete=models.CASCADE, verbose_name="Caso Relacionado")

    # Campos generales del equipo
    modelo = models.CharField(max_length=100, verbose_name="Modelo del Equipo")
    numero_serie = models.CharField(max_length=100, unique=True, verbose_name="Número de Serie")
    estado_fisico = models.TextField(verbose_name="Detalles del Estado Físico", help_text="Rayones, golpes, falta de teclas, etc.")
    
    tipo_equipo = models.CharField(
        max_length=10,
        choices=TIPO_EQUIPO_CHOICES,
        default='LAPTOP',
        verbose_name="Tipo de Equipo"
    )

    def __str__(self):
        return f"{self.tipo_equipo}: {self.modelo} ({self.numero_serie})"

    class Meta:
        verbose_name = "Equipo"
        verbose_name_plural = "Equipos"


class DetalleLaptop(models.Model):
    """Detalles específicos para una Laptop."""
    # Relación Uno a Uno: equipo_id es la PK y la FK al mismo tiempo.
    equipo = models.OneToOneField(
        Equipo, 
        on_delete=models.CASCADE, 
        primary_key=True, 
        verbose_name="Equipo (Laptop)"
    )
    
    dejo_cargador = models.BooleanField(default=False, verbose_name="¿Dejó cargador?")
    dejo_funda = models.BooleanField(default=False, verbose_name="¿Dejó funda o estuche?")

    def __str__(self):
        return f"Detalles de Laptop para Caso: {self.equipo.caso.numero_caso}"

    class Meta:
        verbose_name = "Detalle de Laptop"
        verbose_name_plural = "Detalles de Laptops"
        
        
class DetalleImpresora(models.Model):
    """Detalles específicos para una Impresora."""
    # Relación Uno a Uno: equipo_id es la PK y la FK al mismo tiempo.
    equipo = models.OneToOneField(
        Equipo, 
        on_delete=models.CASCADE, 
        primary_key=True, 
        verbose_name="Equipo (Impresora)"
    )

    nivel_tinta = models.CharField(
        max_length=10,
        choices=NIVEL_TINTA_CHOICES,
        default='MEDIO',
        verbose_name="Nivel de Tinta Estimado"
    )
    dejo_cable_corriente = models.BooleanField(default=False, verbose_name="¿Dejó cable de corriente?")
    dejo_cable_datos = models.BooleanField(default=False, verbose_name="¿Dejó cable de datos (USB/Red)?")

    def __str__(self):
        return f"Detalles de Impresora para Caso: {self.equipo.caso.numero_caso}"

    class Meta:
        verbose_name = "Detalle de Impresora"
        verbose_name_plural = "Detalles de Impresoras"