
import numpy as np
import pandas as pd
from Planta import generar_planta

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