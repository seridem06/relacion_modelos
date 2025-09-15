# blog/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # La URL raíz de la app podría ser la lista de entradas
    path('', views.lista_entradas, name='lista_entradas'), 
    
    # Las URLs para autores
    path('autores/', views.lista_autores, name='lista_autores'),
    path('autores/crear/', views.crear_autor, name='crear_autor'),
    path('autor/<int:autor_id>/', views.entradas_por_autor, name='entradas_por_autor'),
]