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

    for p in produccion:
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
        raise ValueError("Las demandas no puendes estar vacias")

    acumulador = 0

    for d in demandas:
        acumulador += d

    return acumulador / len(demandas)

print(demanda_promedio([10, 20, 30]))

