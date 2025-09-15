# blog/forms.py

from django import forms
from .models import Autor

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ['nombre'] # <-- ¡CORREGIDO!
        
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Nombre completo del autor'}),
            # Ya no necesitamos el widget para email
        }