from django.shortcuts import render
from .forms import NombreForms

# Create your views here.

def formulario_nombre(request):
    if request.method == 'POST':
        form = NombreForms(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data['nombre']
            return render(request, 'usuarios/data_usuario.html', {
                'form': NombreForms(),
                'nombre': nombre
                })
    else:
        form = NombreForms()

    return render(request, 'usuarios/formulario.html', {'form': form})
    