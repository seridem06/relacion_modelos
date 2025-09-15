# blog/views.py

from django.shortcuts import render, get_object_or_404, redirect
from .models import Entrada, Autor
from .forms import AutorForm # Asumo que tienes este archivo de la vez anterior

def lista_entradas(request):
    """Muestra todas las entradas."""
    entradas = Entrada.objects.all().order_by('-fecha_publicacion') # O como se llame tu campo de fecha
    return render(request, 'blog/lista_entradas.html', {'entradas': entradas})

def lista_autores(request):
    """Muestra todos los autores."""
    autores = Autor.objects.all()
    return render(request, 'blog/lista_autores.html', {'autores': autores})

def entradas_por_autor(request, autor_id):
    """Muestra las entradas de un autor específico."""
    autor = get_object_or_404(Autor, pk=autor_id)
    entradas = Entrada.objects.filter(autor=autor).order_by('-fecha_publicacion')
    return render(request, 'blog/entradas_por_autor.html', {'autor': autor, 'entradas': entradas})

def crear_autor(request):
    """Muestra el formulario para crear un autor."""
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_autores')
    else:
        form = AutorForm()
    return render(request, 'blog/crear_autor.html', {'form': form})