from django.urls import path
from django import views
from . import views

urlpatterns = [
    # Ruta 1: Creación de un nuevo caso
    path('', views.soporte_recepcion_equipo, name='soporte_recepcion_equipo'),

    # Ruta 2: Listado de todos los casos (Dashboard de Recepción)
    path('casos/', views.soporte_lista_casos, name='soporte_lista_casos'),
    
    # Ruta 3: Detalle de un caso específico (Usamos 'caso_id' para que coincida con la plantilla)
    path('caso/detalle/<int:caso_id>/', views.soporte_detalle_caso, name='soporte_detalle_caso'),

    # Ruta 4: Actualización de un caso específico (Update)
    path('caso/actualizar/<int:caso_id>/', views.soporte_actualizar_caso, name='soporte_actualizar_caso'),
]