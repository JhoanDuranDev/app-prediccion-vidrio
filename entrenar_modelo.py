import os
import pandas as pd
from pickle import dump
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn import svm

# 1. Cargar dataset oficial de UCI directamente desde la red (sin rutas locales)
url_uci = r'C:\Users\Admin\Downloads\glass+identification\glass.data'

columnas = ["Id", "RI", "Na", "Mg", "Al", "Si", "K", "Ca", "Ba", "Fe", "Type"]
glass_data = pd.read_csv(url_uci, names=columnas).drop("Id", axis=1)

# 2. Limpiar outliers en Potasio (K >= 2)
glass_data = glass_data.drop(glass_data[glass_data['K'] >= 2].index)

# 3. Separar X e y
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