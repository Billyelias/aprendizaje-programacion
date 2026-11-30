
import numpy as np
import pandas as pd

def generar_planta(n=2000, semilla=0):
    rng = np.random.default_rng(semilla)
    temperatura = rng.normal(200, 10, n)
    presion = rng.normal(50, 5, n)
    velocidad = rng.normal(100, 15, n)
    humedad = rng.uniform(20, 80, n)
    proveedor = rng.choice(['A ', 'B', 'C'], size=n, p=[0.5, 0.3, 0.2])
    turno = rng.choice(['manana', 'tarde', 'noche'], size=n)
    id_lote = rng.permutation(n)
    fuera_ventana = (np.abs(temperatura - 200) > 12).astype(float)
    presion_alta = (presion > 54).astype(float)
    z = (
        -2.4
        + 2.2 * fuera_ventana
        + 1.6 * presion_alta
        + 2.4 * fuera_ventana * presion_alta
        + 0.04 * (velocidad - 100)
        + 0.9 * (proveedor == 'B')

    )

    prob = 1 / (1 + np.exp(-z))
    defecto = rng.binomial(1, prob)
    return pd.DataFrame(
        {
            'temperatura': temperatura,
            'presion' : presion,
            'velocidad' : velocidad,
            'humedad' : humedad,
            'proveedor' : proveedor,
            'turno' : turno,
            'id_lote' : id_lote,
            'defecto' : defecto,   
        }
    )