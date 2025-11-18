from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Cliente
from django.db.models import Q

# Create your views here.
TEMPLATE_DIRS = (
    'os.path.join(BASE_DIR, "templates")',
)

def index(request):
    return render(request, 'index.html')

def listar(request):
    if request.method == 'POST':
        palabra = request.POST.get('keyword')
        lista = Cliente.objects.all()
        if palabra is not None:
            resultado_busqueda = lista.filter(
                Q(id__icontains=palabra) |
                Q(nombre__icontains=palabra) |
                Q(telefono__icontains=palabra)
            )
            datos = {'clientes': resultado_busqueda}
            return render(request, 'crud_clientes/listar.html', datos)
        else: 
            datos = {'clientes': lista}
            return render(request, 'crud_clientes/listar.html', datos) 
    else:
        users = Cliente.objects.order_by('-id')[:10]
        datos = {'clientes': users}
        return render(request, 'crud_clientes/listar.html', datos)   

def agregar(request):
    if request.method == 'POST':
        if request.POST.get('nombre') and request.POST.get('direccion') and request.POST.get('telefono'):
            cliente = Cliente()
            cliente.nombre = request.POST.get('nombre')
            cliente.direccion = request.POST.get('direccion')
            cliente.telefono = request.POST.get('telefono')
            cliente.save()
            return redirect ('listar')
    else:
        return render(request, 'crud_clientes/agregar.html') 

def actualizar(request, idCliente):
    try:
        if request.method == 'POST':
            if request.POST.get('id') and request.POST.get('nombre') and request.POST.get('direccion') and request.POST.get('telefono'):
                cliente = Cliente()
                cliente.id = request.POST.get('id')
                cliente.nombre = request.POST.get('nombre')
                cliente.direccion = request.POST.get('direccion')
                cliente.telefono = request.POST.get('telefono')
                cliente.save()
                return redirect ('listar')

        else:
            users = Cliente.objects.all()
            cliente = Cliente.objects.get(id=idCliente)
            datos = { 'clientes': users, 'cliente': cliente }
            return render(request, 'crud_clientes/actualizar.html', datos)
        
    except Cliente.DoesNotExist:
        users = Cliente.objects.all()
        cliente = None
        datos = { 'clientes': users, 'cliente': cliente }
        return render(request, 'crud_clientes/actualizar.html', datos)

def eliminar(request, idCliente):
    try:
        if request.method == 'POST':
            if request.POST.get('id'):
                id_borrar = request.POST.get('id')
                tupla = Cliente.objects.get(id=id_borrar)
                tupla.delete()
                return redirect ('listar')
        else:
            users = Cliente.objects.all()
            cliente = Cliente.objects.get(id = idCliente)
            datos = { 'clientes': users, 'cliente': cliente }
            return render(request, 'crud_clientes/eliminar.html', datos)  
    except Cliente.DoesNotExist:
        users = Cliente.objects.all()
        cliente = None
        datos = { 'clientes': users, 'cliente': cliente }
        return render(request, 'crud_clientes/eliminar.html', datos)