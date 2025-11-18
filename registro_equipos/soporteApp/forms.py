from django import forms
from .models import Caso, Equipo, DetalleLaptop, DetalleImpresora, TIPO_EQUIPO_CHOICES, NIVEL_TINTA_CHOICES 
from personalApp.models import Tecnico
from clientesApp.models import Cliente


# FORMULARIOS PRINCIPALES (Caso y Equipo)

class CasoForm(forms.ModelForm):
    """
    Formulario para el modelo Caso. 
    Permite seleccionar Cliente y Técnico y registrar el diagnóstico inicial.
    """
    # Sobreescribimos los campos Cliente y Técnico para usar ModelChoiceField 
    # y así asegurar que los datos de las otras apps se manejen correctamente.
    cliente = forms.ModelChoiceField(
        queryset=Cliente.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control select2'}),
        label="Cliente"
    )
    tecnico_asignado = forms.ModelChoiceField(
        queryset=Tecnico.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control select2'}),
        label="Técnico Asignado"
    )

    class Meta:
        model = Caso
        fields = [
            'cliente', 
            'tecnico_asignado', 
            'diagnostico_tecnico'
        ]
        # Widgets para mejor apariencia (usando clases Bootstrap/Xentelella)
        widgets = {
            'diagnostico_tecnico': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        labels = {
            'diagnostico_tecnico': 'Diagnóstico Inicial (Recepción)',
        }

class EquipoForm(forms.ModelForm):
    """
    Formulario para el modelo Equipo.
    """
    # Usamos Select en lugar de RadioSelect para el tipo de equipo, 
    # aunque ambas opciones son válidas.
    tipo_equipo = forms.ChoiceField(
        choices=TIPO_EQUIPO_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'}),
        label="Tipo de Equipo"
    )

    class Meta:
        model = Equipo
        fields = [
            'modelo', 
            'numero_serie', 
            'estado_fisico', 
            'tipo_equipo'
        ]
        widgets = {
            'modelo': forms.TextInput(attrs={'class': 'form-control'}),
            'numero_serie': forms.TextInput(attrs={'class': 'form-control'}),
            'estado_fisico': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            # 'tipo_equipo' está definido como ChoiceField arriba
        }
        labels = {
            'estado_fisico': 'Detalles del Estado Físico (Rayones, golpes, etc.)',
        }


# ---------------------------------------------------------------------
# FORMULARIOS DETALLE (Opcionales / Condicionales)
# ---------------------------------------------------------------------

class DetalleLaptopForm(forms.ModelForm):
    """
    Formulario para el modelo DetalleLaptop (Checkboxes).
    """
    # Los campos BooleanField por defecto ya se renderizan como checkboxes.
    class Meta:
        model = DetalleLaptop
        fields = [
            'dejo_cargador', 
            'dejo_funda'
        ]
        # No se necesitan widgets si usamos el valor por defecto de Django
        # widgets = {
        #     'dejo_cargador': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        #     'dejo_funda': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        # }


class DetalleImpresoraForm(forms.ModelForm):
    """
    Formulario para el modelo DetalleImpresora.
    """
    # El campo nivel_tinta usa la lista NIVEL_TINTA_CHOICES definida en models.py
    nivel_tinta = forms.ChoiceField(
        choices=NIVEL_TINTA_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'}),
        label="Nivel de Tinta Estimado"
    )

    class Meta:
        model = DetalleImpresora
        fields = [
            'nivel_tinta', 
            'dejo_cable_corriente', 
            'dejo_cable_datos'
        ]
        # Dejamos los BooleanFields sin widget explícito, usarán el checkbox por defecto.
        # widgets = {
        #     'nivel_tinta': forms.Select(attrs={'class': 'form-control'}), # Ya definido arriba
        # }