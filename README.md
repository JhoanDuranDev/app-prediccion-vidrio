App de Predicción de Tipo de Vidrio (Django + Machine Learning + Render)Este proyecto implementa un modelo predictivo entrenado con Scikit-Learn (SVM) para clasificar tipos de vidrio a partir de sus propiedades físicas y químicas, desplegado como una aplicación web utilizando Django y publicado en la nube de forma gratuita mediante Render.📁 Estructura del ProyectoProyecto_Vidrio/
├── .gitignore
├── manage.py
├── requirements.txt
├── entrenar_modelo.py
├── gettingstarted/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── hello/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── views.py
    ├── forms.py
    ├── clasificacion.py
    ├── modelos/
    │   └── modelo2.pkl
    └── templates/
        └── index.html
🚀 Paso 1: Configuración del Entorno Virtual e Instalación de LibreríasCrea la carpeta principal del proyecto y accede a ella desde la terminal:mkdir Proyecto_Vidrio
cd Proyecto_Vidrio
Crea y activa un entorno virtual:Windows:python -m venv venv
venv\Scripts\activate
Mac / Linux:python3 -m venv venv
source venv/bin/activate
Instala las dependencias necesarias:pip install django gunicorn scikit-learn numpy pandas whitenoise
🏗️ Paso 2: Creación de la Estructura Base en DjangoCrea el proyecto principal gettingstarted en la raíz:django-admin startproject gettingstarted .
Crea la aplicación interna hello:python manage.py startapp hello
Crea las carpetas para el modelo serializado y las plantillas HTML:Windows:mkdir hello\modelos
mkdir hello\templates
Mac / Linux:mkdir -p hello/modelos hello/templates
🧠 Paso 3: Entrenamiento y Exportación del Modelo (modelo2.pkl)Crea el archivo entrenar_modelo.py en la raíz del proyecto para entrenar el modelo SVM con el dataset oficial de UCI y guardarlo con pickle:import os
import pandas as pd
from pickle import dump
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn import svm

# 1. Cargar dataset oficial de UCI
url_uci = "https://archive.ics.uci.edu/ml/machine-learning-databases/glass/glass.data"
columnas = ["Id", "RI", "Na", "Mg", "Al", "Si", "K", "Ca", "Ba", "Fe", "Type"]
glass_data = pd.read_csv(url_uci, names=columnas).drop("Id", axis=1)

# 2. Limpiar outliers en Potasio (K >= 2)
glass_data = glass_data.drop(glass_data[glass_data['K'] >= 2].index)

# 3. Separar variables predictoras (X) y variable objetivo (y)
y_data = glass_data['Type']
x_data = glass_data.drop('Type', axis=1)

x_train, x_test, y_train, y_test = train_test_split(
    x_data, y_data, test_size=0.2, random_state=42, stratify=y_data
)

# 4. Entrenar modelo SVM con escalado integrado
modelo = make_pipeline(StandardScaler(), svm.SVC(C=10.0, gamma='scale', kernel='rbf'))
modelo.fit(x_train, y_train)

# 5. Guardar el modelo en hello/modelos/modelo2.pkl
os.makedirs(os.path.join('hello', 'modelos'), exist_ok=True)
ruta_salida = os.path.join('hello', 'modelos', 'modelo2.pkl')

with open(ruta_salida, 'wb') as archivo:
    dump(modelo, archivo, -1)

print(f"Modelo entrenado y guardado correctamente en: {ruta_salida}")
Ejecuta el script para generar el archivo .pkl:python entrenar_modelo.py
⚙️ Paso 4: Configuración de gettingstarted/1. gettingstarted/settings.pyPermite cualquier host externo y registra la app hello:ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'hello',
]
2. gettingstarted/urls.pyConfigura la ruta principal hacia la vista index:from django.contrib import admin
from django.urls import path
import hello.views

urlpatterns = [
    path("", hello.views.index, name="index"),
    path("admin/", admin.site.urls),
]
💻 Paso 5: Implementación de la App hello/1. hello/forms.pyDefine el formulario para recibir las 9 variables separadas por punto y coma:from django import forms

class Valueform(forms.Form):
    busqueda = forms.CharField(
        label="Datos del vidrio",
        max_length=150,
        widget=forms.TextInput(attrs={
            'placeholder': 'Ej: 1.52;13.4;3.5;1.2;72.5;0.5;8.7;0.0;0.0',
            'size': '50'
        })
    )
2. hello/clasificacion.pyCarga el modelo con ruta relativa compatible con cualquier servidor y realiza la predicción:import os
import numpy as np
from pickle import load
from django.conf import settings

def cargar_modelo(nombre):
    with open(nombre, 'rb') as input_file:
        modelo = load(input_file)
    return modelo

def clasifica(datos):
    listado = [float(x.strip()) for x in datos.split(';')]
    listado2 = np.array([listado])

    ruta = os.path.join(settings.BASE_DIR, 'hello', 'modelos', 'modelo2.pkl')
    modelo = cargar_modelo(ruta)

    tipo = modelo.predict(listado2)
    return tipo
3. hello/views.pyProcesa la petición POST del formulario y devuelve la predicción a la plantilla HTML:from django.shortcuts import render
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
4. hello/templates/index.htmlInterfaz web para el usuario:<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Predicción de Vidrio</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 650px; margin: 40px auto; padding: 20px; }
        .caja { background: #f4f6f8; padding: 20px; border-radius: 8px; }
        button { padding: 8px 16px; background: #0066cc; color: white; border: none; border-radius: 4px; cursor: pointer; }
        .resultado { margin-top: 20px; font-size: 1.2em; font-weight: bold; color: #1a4d2e; }
    </style>
</head>
<body>
    <div class="caja">
        <h2>Página para predicción de vidrio</h2>
        <p>Ingresar los siguientes datos en ese orden y separados por punto y coma:<br>
        <strong>RI; Na; Mg; Al; Si; K; Ca; Ba; Fe</strong></p>

        <form method="POST">
            {% csrf_token %}
            {{ form.as_p }}
            <button type="submit">Submit</button>
        </form>

        <div class="resultado">
            Predicción: {{ prediccion }}
        </div>
    </div>
</body>
</html>
📦 Paso 6: Archivos para Producción y Prueba LocalCrea requirements.txt en la raíz del proyecto:django
gunicorn
scikit-learn
numpy
pandas
whitenoise
Crea .gitignore en la raíz del proyecto para no subir el entorno virtual a GitHub:venv/
__pycache__/
*.pyc
db.sqlite3
Prueba la aplicación en local:python manage.py runserver
Abre http://127.0.0.1:8000 y prueba con la cadena:
1.52;13.4;3.5;1.2;72.5;0.5;8.7;0.0;0.0🌐 Paso 7: Subida a GitHub y Despliegue en Render1. Subir el proyecto a GitHubCrea un repositorio vacío en GitHub llamado app-prediccion-vidrio y ejecuta en la terminal:git init
git add .
git commit -m "Primer deploy proyecto vidrio"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/app-prediccion-vidrio.git
git push -u origin main
2. Configurar el Web Service en Render (Plan Gratuito)Inicia sesión en render.com con tu cuenta de GitHub.Haz clic en New + $\rightarrow$ Web Service y conecta el repositorio app-prediccion-vidrio.Configura los parámetros de despliegue:Language: Python 3Branch: mainBuild Command: pip install -r requirements.txtStart Command: gunicorn gettingstarted.wsgi:applicationInstance Type: FreeHaz clic en Deploy Web Service y espera a que el estado cambie a Live.🧪 Datos de Prueba y Clases de VidrioEjemplo de prueba: 1.52;13.4;3.5;1.2;72.5;0.5;8.7;0.0;0.0Clases que devuelve el modelo:[1]: Ventanas de edificios (procesadas por flotación)[2]: Ventanas de edificios (no procesadas por flotación)[3]: Ventanas de vehículos (procesadas por flotación)[5]: Recipientes / envases[6]: Vajilla[7]: Faros de vehículos
