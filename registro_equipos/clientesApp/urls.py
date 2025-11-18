from django.urls import path
from django import views
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('listar/', views.listar, name='listar'),
    path('agregar/', views.agregar, name='agregar'),
    path('actualizar/<int:idCliente>', views.actualizar, name='actualizar'),
    path('eliminar/<int:idCliente>', views.eliminar, name='eliminar'),
]