from django import forms

class Valueform(forms.Form):
    busqueda = forms.CharField(
        label="Datos del vidrio",
        max_length=150,
        widget=forms.TextInput(attrs={
            'placeholder': 'Ej: 1.52;13.4;3.5;1.2;72.5;0.5;8.7;0.0;0.0',
            'size': '50'
        })
    )