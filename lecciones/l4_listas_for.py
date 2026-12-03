# =====================================================================
# L4 - LISTAS Y BUCLE FOR | Semana 1 | Finger exercises (FE)
# Reglas: sin IA, sin internet. Puedes releer la lectura L4 y tus archivos.
# PROHIBIDO usar sum(), max(), min() o sorted(): el objetivo es construir
# el bucle tú mismo. Lo reviso en el checkoff.
# Antes de cada FE: subraya cada "raise ValueError" del enunciado.
# Cómo se corrige: ejecuta el archivo. Meta: "L4: 5 /5 FINGER EXERCISES APROBADOS"
# Corre TODAS las pruebas de error del final antes de decir que terminaste.
# NO MODIFIQUES EL CORRECTOR. Si crees que está mal, avísame.
# =====================================================================


# ---------------------------------------------------------------------
# FE1 - Total de unidades producidas (ACUMULADOR)
# Recibe una lista con la producción de cada turno (unidades).
# Devuelve la suma total.
# Validación: lista vacía -> raise ValueError
#             algún valor negativo -> raise ValueError
# ---------------------------------------------------------------------

def total_unidades(produccion):

    acumulador = 0

    if  len(produccion) == 0:
        raise ValueError("La lista no puede estar vacia")

    # [X] Validacion de lista vacia
    # [X] Validacion de numeros negativos

    for p in produccion:
        if p < 0:
            raise ValueError("No se permiten numeros negativos")
        else:
            acumulador += p
    
    return acumulador

print(total_unidades([120, 80, 100]))


# ---------------------------------------------------------------------
# FE2 - ¿Cuántos ítems hay que reponer? (CONTADOR)
# Recibe una lista de stocks (uno por ítem) y un punto de reorden común.
# Devuelve cuántos ítems tienen stock menor o igual al punto de reorden.
# Validación: punto_reorden negativo -> raise ValueError
#             (una lista vacía es válida: devuelve 0)
# ---------------------------------------------------------------------

def contar_reponer(stocks, punto_reorden):

    contador = 0

    if punto_reorden < 0:
        raise ValueError("El punto de reorden no puede ser menor que 0")

    # [X] Validacion de valores negativos

    for s in stocks:
        if s <= punto_reorden:
            contador += 1
    return contador

print(contar_reponer([10, 50, 60, 5], 50))


# ---------------------------------------------------------------------
# FE3 - Demanda máxima (MÁXIMO SIN max())
# Recibe una lista de demandas diarias. Devuelve la mayor.
# Validación: lista vacía -> raise ValueError
# Pista: ¿con qué valor inicial empiezas a comparar? Piensa en una lista
#        donde TODOS los valores sean 0.
# ---------------------------------------------------------------------

def demanda_maxima(demandas):

    if len(demandas) == 0:
        raise ValueError("La demanda diaria no puede estar vacia")

    # [X] Validacion de lista vacia

    mayor = demandas[0]

    for d in demandas:
        if d > mayor:
            mayor = d

    return mayor


print(demanda_maxima([120, 80, 100]))


# ---------------------------------------------------------------------
# FE4 - Demanda promedio
# Devuelve el promedio de la lista (suma / cantidad de elementos).
# Puedes usar len(). No puedes usar sum(): reutiliza tu FE1.
# Validación: lista vacía -> raise ValueError
# ---------------------------------------------------------------------
def demanda_promedio(demandas):

    if len(demandas) == 0:
        raise ValueError("Las demandas no pueden estar vacias")

    # [X] Validacion de lista vacia

    unidades = total_unidades(demandas)

    return unidades / len(demandas)

print(demanda_promedio([10, 20, 100]))

# ---------------------------------------------------------------------
# FE5 - Proyección de stock (range + append)
# Stock inicial, demanda diaria constante y número de días.
# Devuelve una LISTA con el stock al FINAL de cada día.
# El stock nunca baja de 0 (si no alcanza, queda en 0).
# Ejemplo: proyectar_stock(100, 30, 5) -> [70, 40, 10, 0, 0]
# Validación: cualquier argumento negativo -> raise ValueError
#             dias = 0 -> devuelve lista vacía []
# ---------------------------------------------------------------------
def proyectar_stock(stock_inicial, demanda_diaria, dias):

    if (stock_inicial < 0 or demanda_diaria < 0 or dias < 0):
        raise ValueError("Los parametros no pueden ser menores que 0")

    # [X] Validacion de numeros negativos

    stock = []

    for i in range(dias):
        if stock_inicial - demanda_diaria >= 0:
            resultado = stock_inicial - demanda_diaria
            stock_inicial = resultado
        else:
            resultado = 0

        stock.append(resultado)

    return stock


# =====================================================================
# CORRECTOR AUTOMÁTICO - NO MODIFICAR DESDE AQUÍ
# =====================================================================
aprobados = 0

# FE1
assert total_unidades([120, 80, 100]) == 300, "FE1: [120, 80, 100] -> 300"
assert total_unidades([0]) == 0, "FE1: [0] -> 0"
assert total_unidades([50]) == 50, "FE1: un solo turno [50] -> 50"
aprobados = aprobados + 1
print("FE1 aprobado")

# FE2
assert contar_reponer([10, 50, 60, 5], 50) == 3, "FE2: 10, 50 y 5 son <= 50 -> 3"
assert contar_reponer([100, 200], 50) == 0, "FE2: ninguno <= 50 -> 0"
assert contar_reponer([], 50) == 0, "FE2: lista vacía -> 0"
aprobados = aprobados + 1
print("FE2 aprobado")

# FE3
assert demanda_maxima([30, 80, 45]) == 80, "FE3: [30, 80, 45] -> 80"
assert demanda_maxima([80, 30, 45]) == 80, "FE3: el máximo al inicio -> 80"
assert demanda_maxima([30, 45, 80]) == 80, "FE3: el máximo al final -> 80"
assert demanda_maxima([0, 0, 0]) == 0, "FE3: todos 0 -> 0"
assert demanda_maxima([7]) == 7, "FE3: un solo valor -> 7"
aprobados = aprobados + 1
print("FE3 aprobado")

# FE4
assert abs(demanda_promedio([10, 20, 30]) - 20) < 0.001, "FE4: [10, 20, 30] -> 20"
assert abs(demanda_promedio([5, 6]) - 5.5) < 0.001, "FE4: [5, 6] -> 5.5"
aprobados = aprobados + 1
print("FE4 aprobado")

# FE5
assert proyectar_stock(100, 30, 5) == [70, 40, 10, 0, 0], "FE5: (100, 30, 5) -> [70, 40, 10, 0, 0]"
assert proyectar_stock(60, 20, 3) == [40, 20, 0], "FE5: (60, 20, 3) -> [40, 20, 0]"
assert proyectar_stock(50, 0, 2) == [50, 50], "FE5: demanda 0 -> [50, 50]"
assert proyectar_stock(50, 10, 0) == [], "FE5: 0 días -> []"
aprobados = aprobados + 1
print("FE5 aprobado")

print("L4:", aprobados, "/5 FINGER EXERCISES APROBADOS")

# ---------------------------------------------------------------------
# PRUEBAS DE ERROR (manuales): descomenta UNA a la vez, ejecuta,
# confirma ValueError, vuelve a comentar. TODAS deben dar ValueError.
# ---------------------------------------------------------------------
# total_unidades([])
# total_unidades([100, -5, 80])
# contar_reponer([10, 20], -1)
# demanda_maxima([])
# demanda_promedio([])
# proyectar_stock(-10, 5, 3)
# proyectar_stock(100, -5, 3)
# proyectar_stock(100, 5, -1)
