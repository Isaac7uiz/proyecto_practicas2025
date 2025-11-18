from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.db import transaction # Importación para asegurar la integridad de la BD
from .forms import CasoForm, EquipoForm, DetalleLaptopForm, DetalleImpresoraForm
#from .models import TIPO_EQUIPO_CHOICES # Necesario para mostrar las opciones en el contexto
from .models import Caso 
from .models import Equipo, DetalleLaptop, DetalleImpresora, TIPO_EQUIPO_CHOICES, NIVEL_TINTA_CHOICES 
from django.db.models import Q

def soporte_recepcion_equipo(request):
    """
    Vista principal para la recepción de un equipo.
    Maneja el formulario unificado y crea los registros de Caso, Equipo, y Detalle
    en una única transacción atómica.
    """
    error_message = None
    
    # --------------------------------------------------------
    # 1. MANEJO DE ENVÍO DEL FORMULARIO (POST)
    # --------------------------------------------------------
    if request.method == 'POST':
        # Instanciamos los formularios principales con los datos de la petición
        caso_form = CasoForm(request.POST)
        equipo_form = EquipoForm(request.POST)

        # Determinar el formulario de detalle basado en la selección del usuario
        tipo_equipo_seleccionado = request.POST.get('tipo_equipo')
        
        detalle_form = None
        if tipo_equipo_seleccionado == 'LAPTOP':
            detalle_form = DetalleLaptopForm(request.POST)
        elif tipo_equipo_seleccionado == 'IMPRESORA':
            detalle_form = DetalleImpresoraForm(request.POST)
        # Si es 'ESCRITORIO' u 'OTRO', detalle_form sigue siendo None, lo cual es válido.
        
        # 1.1. Validar formularios principales (Caso y Equipo)
        if caso_form.is_valid() and equipo_form.is_valid():
            
            # 1.2. Validar formulario de detalle (si existe)
            # is_detalle_valid es True si no hay formulario de detalle (None) O si es válido.
            is_detalle_valid = (detalle_form is None) or detalle_form.is_valid()

            if is_detalle_valid:
                # Inicia la transacción atómica
                try:
                    with transaction.atomic():
                        
                        # PASO 1: Guardar el Caso
                        nuevo_caso = caso_form.save(commit=False)
                        nuevo_caso.save() # Guarda y genera el numero_caso
                        
                        # PASO 2: Guardar el Equipo, relacionándolo con el Caso
                        nuevo_equipo = equipo_form.save(commit=False)
                        nuevo_equipo.caso = nuevo_caso # Asignar la FK/OneToOne
                        nuevo_equipo.save()
                        
                        # PASO 3: Guardar el Detalle específico (si aplica)
                        if detalle_form:
                            nuevo_detalle = detalle_form.save(commit=False)
                            nuevo_detalle.equipo = nuevo_equipo # Asignar la FK/OneToOne
                            nuevo_detalle.save()
                        
                        # Si todo es exitoso, redirigimos
                        return redirect(reverse('index')) 
                        
                except Exception as e:
                    # Captura cualquier error de la BD (ej. duplicidad de serie)
                    error_message = f"Error crítico al guardar la recepción (Base de Datos): {e}"
                    # Los formularios ya están instanciados con request.POST, se pasarán al contexto
                    # para que el usuario no pierda los datos ingresados.
            else:
                # El formulario de detalle (ej. DetalleImpresora) tiene errores
                error_message = "Error en los campos de detalle del equipo específico."
                # Los formularios ya están instanciados con request.POST.
        else:
            # Caso o Equipo tienen errores de validación (ej. campos vacíos)
            error_message = "Error en los campos principales (Cliente, Técnico o Equipo)."
            # Los formularios ya están instanciados con request.POST.
    
    # --------------------------------------------------------
    # 2. MANEJO DE CARGA INICIAL (GET) O POST CON ERRORES
    # --------------------------------------------------------
    else:
        # Petición GET: Inicializar formularios vacíos
        caso_form = CasoForm()
        equipo_form = EquipoForm()
        detalle_form = None 

    # Para el GET, los formularios de detalle se inicializan vacíos. 
    # Para el POST con error, se inicializan con los datos que fallaron, 
    # usando request.POST si la instancia de detalle_form existe y corresponde.
    contexto = {
        'caso_form': caso_form,
        'equipo_form': equipo_form,
        # Inicialización inteligente de formularios de detalle para rellenar campos
        'detalle_laptop_form': DetalleLaptopForm(request.POST if request.method == 'POST' and tipo_equipo_seleccionado == 'LAPTOP' else None),
        'detalle_impresora_form': DetalleImpresoraForm(request.POST if request.method == 'POST' and tipo_equipo_seleccionado == 'IMPRESORA' else None),
        
        # Datos adicionales para la plantilla
        'tipo_equipo_choices': TIPO_EQUIPO_CHOICES,
        'error_message': error_message,
        'titulo': "Recepción de Equipo Nuevo",
    }

    return render(request, 'crud_caso/recepcion_equipo_form.html', contexto)

def soporte_lista_casos(request):
    """
    Vista para listar todos los casos de soporte registrados.
    Permite búsqueda por número de caso (numero_caso) o nombre de cliente.
    """
    
    # 1. Consulta base: Obtener todos los Casos. 
    # Usamos select_related para traer Cliente y Tecnico con una sola consulta eficiente.
    # Asumo que las relaciones se llaman 'cliente' y 'tecnico_asignado' en el modelo Caso. 
    lista_base = Caso.objects.select_related('cliente', 'tecnico_asignado').order_by('-fecha_recepcion')

    if request.method == 'POST':
        # La búsqueda se realiza a través de un formulario POST
        palabra = request.POST.get('keyword')
        
        if palabra:
            # Filtramos por Número de Caso (icontains) O por Nombre del Cliente (icontains)
            casos_a_mostrar = lista_base.filter(
                Q(numero_caso__icontains=palabra) |
                Q(cliente__nombre__icontains=palabra)
            )
        else: 
            # Si se envía el formulario sin palabra clave, se muestra la lista completa
            casos_a_mostrar = lista_base

    else:
        # Petición GET inicial: Mostramos la lista completa
        casos_a_mostrar = lista_base
        palabra = None

    
    contexto = {
        'casos': casos_a_mostrar,
        'keyword_actual': palabra if palabra else "", # Mantiene el texto buscado en el input
        'titulo': "Dashboard de Casos Recibidos",
    }
    
    # Renderizamos la plantilla de listado (lista_casos.html)
    return render(request, 'crud_caso/lista_casos.html', contexto)

def soporte_detalle_caso(request, caso_id):
    """
    Vista para mostrar todos los detalles de un caso específico.
    Incluye datos de Caso, Equipo y el Detalle específico (Laptop o Impresora).
    (IMPLEMENTACIÓN COMPLETA)
    """
    # 1. Obtener el objeto Caso principal (Caso), incluyendo relaciones Cliente y Técnico
    caso = get_object_or_404(
        Caso.objects.select_related('cliente', 'tecnico_asignado'), 
        pk=caso_id
    )
    
    # 2. Obtener el Equipo asociado (relación OneToOne con Caso)
    equipo = None
    try:
        equipo = Equipo.objects.get(caso=caso)
    except Equipo.DoesNotExist:
        # Si no hay equipo, el proceso termina aquí.
        pass 

    # 3. Obtener el Detalle específico (Laptop o Impresora) si existe un equipo
    detalle = None
    if equipo:
        if equipo.tipo_equipo == 'LAPTOP':
            try:
                # Intenta obtener el detalle de Laptop
                detalle = DetalleLaptop.objects.get(equipo=equipo)
            except DetalleLaptop.DoesNotExist:
                pass
        elif equipo.tipo_equipo == 'IMPRESORA':
            try:
                # Intenta obtener el detalle de Impresora
                detalle = DetalleImpresora.objects.get(equipo=equipo)
            except DetalleImpresora.DoesNotExist:
                pass

    contexto = {
        'caso': caso,
        'equipo': equipo,
        'detalle': detalle,
        'titulo': f"Detalles del Caso N° {caso.numero_caso}",
    }
    
    # Renderiza la plantilla detalle_caso.html
    return render(request, 'crud_caso/detalle_caso.html', contexto)

def soporte_actualizar_caso(request, caso_id):
    """
    Vista para actualizar un caso, su equipo y sus detalles.
    """
    # 1. Obtener objetos principales
    caso = get_object_or_404(
        Caso.objects.select_related('cliente', 'tecnico_asignado'), 
        pk=caso_id
    )
    equipo = get_object_or_404(Equipo, caso=caso)
    
    # Intentamos obtener los detalles específicos (pueden no existir si es OTRO/ESCRITORIO)
    try:
        detalle_laptop = DetalleLaptop.objects.get(equipo=equipo)
    except DetalleLaptop.DoesNotExist:
        detalle_laptop = None
        
    try:
        detalle_impresora = DetalleImpresora.objects.get(equipo=equipo)
    except DetalleImpresora.DoesNotExist:
        detalle_impresora = None
    
    # Inicializar formularios
    # Usamos 'instance' para precargar los datos existentes
    caso_form = CasoForm(request.POST or None, instance=caso)
    equipo_form = EquipoForm(request.POST or None, instance=equipo)
    
    # Inicializar el formulario de detalle correcto (si existe)
    detalle_form = None
    if equipo.tipo_equipo == 'LAPTOP' and detalle_laptop:
        detalle_form = DetalleLaptopForm(request.POST or None, instance=detalle_laptop)
    elif equipo.tipo_equipo == 'IMPRESORA' and detalle_impresora:
        detalle_form = DetalleImpresoraForm(request.POST or None, instance=detalle_impresora)


    if request.method == 'POST':
        # 2. Procesar el POST: Validar todos los formularios
        
        # Validación de formularios de caso y equipo (siempre presentes)
        if caso_form.is_valid() and equipo_form.is_valid():
            
            # Validación condicional del detalle
            detalle_valido = True
            if detalle_form:
                detalle_valido = detalle_form.is_valid()

            if detalle_valido:
                # 3. Guardar los cambios si todo es válido
                caso_form.save()
                equipo_form.save()
                if detalle_form:
                    detalle_form.save()
                
                # Redirigir al detalle del caso para ver los cambios
                return redirect(reverse('soporte_detalle_caso', kwargs={'caso_id': caso.id}))
            
            # Si el detalle no es válido, se sigue a la sección de render
            
        else:
            # Si caso o equipo no son válidos, se sigue a la sección de render
            pass # Los errores serán mostrados por el formulario en la plantilla

    # 4. Preparar contexto para GET o POST con errores
    contexto = {
        'caso': caso,
        'caso_form': caso_form,
        'equipo_form': equipo_form,
        'detalle_form': detalle_form, # Se pasa el formulario de detalle correcto
        'tipo_equipo': equipo.tipo_equipo, # Necesario para la lógica JS
        'titulo': f"Actualizar Caso N° {caso.numero_caso}",
    }
    
    # Usaremos una plantilla específica para la actualización
    return render(request, 'crud_caso/actualizar_caso_form.html', contexto)