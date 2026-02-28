from django.shortcuts import render
from .forms import NombreForms, ContactForm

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
    

def contact_form(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data['nombre']
            mensaje = form.cleaned_data['mensaje']

            ## Podemos manejar los datos para casos como: enviarlos en un email, api, guardalos en BD, 
            
            return render(request, 'usuarios/resultado_contacto.html', {
                "nombre": nombre,
                "mensaje": mensaje
            })
    else: 
        form = ContactForm()
    
    return render(request, 'usuarios/contacto.html', {"form": form})



