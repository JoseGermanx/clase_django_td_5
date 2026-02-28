
from django import forms

class NombreForms(forms.Form):
    nombre = forms.CharField(
        max_length=10,
        label="Nombre",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Escribe tu nombre"
        })
    )
