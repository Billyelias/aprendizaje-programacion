
import numpy as np

# Ejercicio 1

def calcular_cumplimiento(uni_reales, unid_meta):

    
    if not 0 <= uni_reales:
        raise ValueError('Las unidaes reales no pueden ser menores que 0')
    if not 0 < unid_meta:
        raise ValueError('Las unidades meta no puede ser menores o iguales que 0')

    return round(uni_reales/unid_meta*100, 1)

assert calcular_cumplimiento(0, 100) == 0
assert calcular_cumplimiento(101, 100) == 101

def evaluar_plan(cumplimiento):
    if not 0 <= cumplimiento <= 200:
        raise ValueError('El cumplimiento no esta en el rago permitido [0-100]')
    if cumplimiento >= 95:
        return 'Optimo'
    elif cumplimiento >= 80:
        return 'Aceptable'
    else:
        return 'Critico'

assert evaluar_plan(100) == 'Optimo'
assert evaluar_plan(80) == 'Aceptable'
assert evaluar_plan(79) == 'Critico'
assert evaluar_plan(0) == 'Critico'


# Ejercicio 2

rng = np.random.default_rng(0)
arr1 = rng.uniform(low=0.75, high=0.99, size= 21)
arr2 = rng.uniform(low=0.7, high=0.95, size= 21)
arr3 = rng.uniform(low=0.85, high=1, size=21)

from s1_oee import calcular_oee
from s1_oee import clasificar_oee

combinado = zip(arr1, arr2, arr3)

resultado = []
for disp, rend, cal in combinado:
    oee = calcular_oee(disp, rend, cal)
    resultado.append(oee)
print(resultado)

turno = 0
for oee in resultado:
    if clasificar_oee(oee) == 'Clase mundial':
        turno += 1

print(f"Hay {turno} tunos/s en 'clase mundia' ")


# Ejercicio 3

def n_calcular_oee(disp, rend, cal):

    if not np.all((disp >= 0) & (disp <= 1)):
        raise ValueError('La disponibilidad esta fuera del rango [0-1]')
    if not np.all((rend >= 0) & (rend <= 1)):
        raise ValueError('El rendimiento esta fuera del rango [0-1]')
    if not np.all((cal >= 0) & (cal <= 1)):
        raise ValueError('La calidad esta fuera del rango [0=1]')

    return np.round(disp*rend*cal*100, 1)

def n_claificacion_oee(valor):

    if not np.all((valor >= 0) & (valor <= 100)):
        raise ValueError('El valor esta fuera del rango permitido [o-1]')

    condiciones = [
        valor >= 85,
        valor >= 60
    ]

    categorias = [
        'Clase mundial',
        'Aceptable'
    ]

    return np.select(condiciones, categorias, default='Bajo')


oee_arr = n_calcular_oee(arr1, arr2, arr3)
clasif_arr = n_claificacion_oee(oee_arr)

assert oee_arr[0] == calcular_oee(arr1[0], arr2[0], arr3[0])
assert clasif_arr[0] == clasificar_oee(oee_arr[0])
