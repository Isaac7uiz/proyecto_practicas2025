from django.urls import path
from . import views  # Importa las vistas de esta aplicación

urlpatterns = [
    # Ruta base: http://127.0.0.1:8000/personal/
    path('', views.personal_listado, name='personal_listado'), 
    
    # http://127.0.0.1:8000/personal/agregar/
    path('agregar/', views.personal_agregar, name='personal_agregar'),
    
    # http://127.0.0.1:8000/personal/actualizar/5/
    path('actualizar/<int:idTecnico>/', views.personal_actualizar, name='personal_actualizar'),
    
    # http://127.0.0.1:8000/personal/eliminar/5/
    path('eliminar/<int:idTecnico>/', views.personal_eliminar, name='personal_eliminar'),
]