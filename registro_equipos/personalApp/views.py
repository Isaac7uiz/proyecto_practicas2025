from django.shortcuts import render, redirect
from django.http import HttpResponse 
from .models import Tecnico
from django.db.models import Q

# ---------------------------------------------------------------------
# VISTAS DE LECTURA (READ)
# ---------------------------------------------------------------------

def personal_listado(request):

    # 1. Definimos la lista base de todos los técnicos ordenada por ID descendente
    lista_base = Tecnico.objects.order_by('-id')

    if request.method == 'POST':
        # La búsqueda se maneja por POST desde el formulario HTML
        palabra = request.POST.get('keyword')
        
        if palabra:
            # Filtramos usando Q para hacer búsquedas tipo OR en varios campos
            resultado_busqueda = lista_base.filter(
                Q(id__icontains=palabra) |
                Q(nombre__icontains=palabra) |
                Q(telefono__icontains=palabra)
            )
            tecnicos_a_mostrar = resultado_busqueda
            
        else: 
            # Si el POST viene sin palabra clave, mostramos toda la lista base
            tecnicos_a_mostrar = lista_base

    else:
        # Petición GET inicial: Mostramos la lista completa
        tecnicos_a_mostrar = lista_base
        palabra = None # Aseguramos que la variable 'palabra' sea None

    
    # Preparamos los datos para la plantilla
    datos = {
        # CLAVE: Usamos 'tecnicos' porque la plantilla espera ese nombre
        'tecnicos': tecnicos_a_mostrar, 
        'keyword_actual': palabra if palabra else "", # Para mantener el término de búsqueda en el input
    }
 
    return render(request, 'crud_personal/lista_tecnico.html', datos)


# ---------------------------------------------------------------------
# VISTAS DE ESCRITURA (CREATE, UPDATE, DELETE)
# ---------------------------------------------------------------------

def personal_agregar(request):
    if request.method == 'POST':
        if request.POST.get('nombre') and request.POST.get('telefono'):
            tecnico = Tecnico()
            tecnico.nombre = request.POST.get('nombre')
            tecnico.telefono = request.POST.get('telefono')
            tecnico.save()
            return redirect ('personal_listado')
    else:
        return render(request, "crud_personal/agregar_tecnico.html")


def personal_actualizar(request, idTecnico):
    try:
        if request.method == 'POST':
            if request.POST.get('id') and request.POST.get('nombre') and request.POST.get('telefono'):
                tecnico = Tecnico()
                tecnico.id = request.POST.get('id')
                tecnico.nombre = request.POST.get('nombre')
                tecnico.telefono = request.POST.get('telefono')
                tecnico.save()
                return redirect ('personal_listado')

        else:
            tecnicos = Tecnico.objects.all()
            tecnico = Tecnico.objects.get(id=idTecnico)
            datos = { 'tecnicos': tecnicos, 'tecnico': tecnico }
            return render(request, 'crud_personal/actualizar_tecnico.html', datos)
        
    except Tecnico.DoesNotExist:
        tecnicos = Tecnico.objects.all()
        tecnico = None
        datos = { 'tecnicos': tecnicos, 'tecnico': tecnico }
        return render(request, 'crud_personal/actualizar_tecnico.html', datos)

def personal_eliminar(request, idTecnico):
    try:
        if request.method == 'POST':
            if request.POST.get('id'):
                id_borrar = request.POST.get('id')
                tupla = Tecnico.objects.get(id=id_borrar)
                tupla.delete()
                return redirect ('personal_listado')
        else:
            tecnicos = Tecnico.objects.all()
            tecnico = Tecnico.objects.get(id = idTecnico)
            datos = { 'tecnicos': tecnicos, 'tecnico': tecnico }
            return render(request, 'crud_personal/eliminar_tecnico.html', datos)  
    except Tecnico.DoesNotExist:
        tecnicos = Tecnico.objects.all()
        tecnico = None
        datos = { 'tecnicos': tecnicos, 'tecnico': tecnico }
        return render(request, 'crud_personal/eliminar_tecnico.html', datos)