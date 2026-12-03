import os
import numpy as np
from pickle import load
from django.conf import settings

def cargar_modelo(nombre):
    with open(nombre, 'rb') as input_file:
        modelo = load(input_file)
    return modelo

def clasifica(datos):
    # Convertir cada valor separado por ';' en número decimal (float)
    listado = [float(x.strip()) for x in datos.split(';')]
    listado2 = np.array([listado])

    ruta = os.path.join(settings.BASE_DIR, 'hello', 'modelos', 'modelo2.pkl')
    modelo = cargar_modelo(ruta)

    tipo = modelo.predict(listado2)
    return tipo