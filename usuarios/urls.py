
from django.urls import path

from .views import formulario_nombre, contact_form

urlpatterns = [
    path('form/', formulario_nombre, name='formulario'),
    path('contacto/', contact_form, name='contacto')
]