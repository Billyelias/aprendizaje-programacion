
import numpy as np
import pandas as pd
from planta import generar_planta

pd.set_option('display.width', 120)
pd.set_option('display.max_columns', 20)

datos = generar_planta(n=2000, semilla=0)
print(datos.shape)
print(datos.head())
print(datos.dtypes)

print(round(datos['defecto'].mean(), 3))
print(datos.groupby('proveedor')['defecto'].mean().round(3))
tramos = pd.cut(datos['temperatura'], bins=[0, 180, 190, 200, 210, 220, 400])
print(datos.groupby(tramos, observed=True)['defecto'].mean().round(3))

from sklearn.model_selection import train_test_split

X = pd.get_dummies(datos.drop(columns='defecto'), columns=['proveedor', 'turno'], dtype=int)
y = datos['defecto']
X_ent, X_pru, y_ent, y_pru = train_test_split(
    X, y, test_size=0.25, random_state=0, stratify=y
)
print(X_ent.shape, X_pru.shape)
print(round(y_ent.mean(), 3), round(y_pru.mean(), 3))