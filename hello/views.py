from django.shortcuts import render
from .forms import Valueform
from .clasificacion import clasifica

def index(request):
    prediccion = "Pendiente clasificar"

    if request.method == 'POST':
        form = Valueform(request.POST)
        if form.is_valid():
            parametro = form.cleaned_data['busqueda']
            try:
                prediccion = clasifica(parametro)
            except Exception as e:
                prediccion = f"Error en formato de datos: {e}"
        return render(request, "index.html", {'form': form, 'prediccion': prediccion})
    else:
        form = Valueform(initial={'busqueda': ''})
        return render(request, "index.html", {'form': form, 'prediccion': prediccion})