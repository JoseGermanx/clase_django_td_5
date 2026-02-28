
from django.urls import path

from .views import formulario_nombre

urlpatterns = [
    path('form/', formulario_nombre, name='formulario')
]