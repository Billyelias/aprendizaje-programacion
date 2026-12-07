# =====================================================================
# PROBLEM SET 1 - CLASIFICADOR DE INVENTARIO | Semana 1
# Plazo: sábado 6 dic. Checkoff: domingo 7 (me explicas cada línea).
# Usa SOLO lo visto en L1-L4. Prohibido sum(), max(), min(), sorted().
# Reutiliza tus funciones: si una función ya calcula algo, llámala.
# NO MODIFIQUES EL CORRECTOR.
# =====================================================================
#
# CONTEXTO
# Una bodega mayorista de Los Olivos maneja 5 productos. Hoy el encargado
# revisa el stock "a ojo" y pide cuando le parece. Resultado: quiebres de
# stock en productos de alta rotación y capital inmovilizado en otros.
# Tu programa calcula el punto de reorden de cada producto, lo clasifica
# y dice cuánto pedir.
#
# ---------------------------------------------------------------------
# PARTE 0 - ANTES DE PROGRAMAR (responde aquí, en comentarios, 3-5 líneas c/u)
# (Se evalúa en el checkoff igual que el código)
#
# P1. ¿Qué DECISIÓN mejora este programa y quién la toma?
#   Este programa mejora la decisión de reposición de inventario: qué productos pedir,
#   cuándo hacerlo y en qué cantidad exacta, bajo un modelo de demanda constante.
#   La decisión final en la operación diaria la toma únicamente el encargado de la
#   bodega mayorista, apoyándose en los cálculos del sistema para evitar quiebres
#   de stock y capital inmovilizado.
#  
# P2. ¿Qué paso del proceso actual del encargado sobra o se puede eliminar?
#   Sobra la revisión visual del inventario ("al ojo") y el criterio subjetivo de pedir
#   "cuando le parece". Este paso empírico se reemplaza por el cálculo del Punto de
#   Reorden (ROP), que es el nivel de stock que dispara la orden de pedido (demanda
#   durante el lead time más el stock de seguridad o colchón), eliminando errores de
#   cálculo manual y estandarizando el momento exacto de compra.
#
# P3. ¿Qué COSTO reduce? Nombra 2 costos concretos (en soles o en horas).
#   1) Costo de tiempo operativo: al tener alertas claras con el ROP, la revisión del
#   encargado baja de 3 a 2 horas diarias, ahorrando 1 hora/día. 2) Costo por ventas
#   perdidas: asumiendo un producto de precio S/ 15 y costo S/ 12 (margen perdido de
#   S/ 3/unidad), si los quiebres bajan de 10 a 3 ventas perdidas al día, se recuperan
#   7 ventas diarias, ahorrando S/ 21 al día (S/ 630 al mes).
#
#
# ---------------------------------------------------------------------
# NUEVO (no visto en L4): recorrer VARIAS listas en paralelo con un índice.
#
#   productos = ["aceite", "arroz"]
#   stocks    = [40, 300]
#   for i in range(len(productos)):      # i toma 0, 1
#       print(productos[i], stocks[i])   # el elemento i de cada lista
#
# Todas las listas deben tener la MISMA longitud; si no, hay un error de datos.
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# PARTE 1 - Punto de reorden de UN producto
# ROP = demanda_diaria * lead_time_dias + stock_seguridad
# Validación: cualquier argumento negativo -> raise ValueError
# ---------------------------------------------------------------------
def punto_reorden(demanda_diaria, lead_time_dias, stock_seguridad):

    # [X] Validacion de numeros negativos

    if (demanda_diaria < 0 or lead_time_dias < 0 or stock_seguridad < 0):
        raise ValueError("Los parametros no pueden ser menores que 0")

    return demanda_diaria * lead_time_dias + stock_seguridad

# ---------------------------------------------------------------------
# PARTE 2 - Estado de UN producto
#   stock < stock_seguridad          -> "CRITICO"
#   si no, stock <= punto_reorden    -> "REPONER"
#   si no                            -> "OK"
# Validación: stock negativo -> raise ValueError
#             stock_seguridad > punto_reorden -> raise ValueError
# ---------------------------------------------------------------------
def estado_producto(stock, punto_reorden, stock_seguridad):

    # [X] Validacion de valores negativos
    # [X] Validacion de valores menores a otros

    if stock < 0:
        raise ValueError("El stock no puede ser menor que 0")
    if stock_seguridad > punto_reorden:
        raise ValueError("El stock de seguridad no puede ser mayor que el punto de reorden")

    if stock < stock_seguridad:
        return "CRITICO"
    elif stock <= punto_reorden:
        return "REPONER"
    else:
        return "OK"

# ---------------------------------------------------------------------
# PARTE 3 - Cantidad a pedir de UN producto (regla de L3 FE5)
#   "CRITICO" -> lote + (stock_seguridad - stock)
#   "REPONER" -> lote
#   "OK"      -> 0
# Debes USAR estado_producto() dentro de esta función (no repitas los if).
# Validación: lote <= 0 -> raise ValueError
# ---------------------------------------------------------------------
def cantidad_pedir(stock, punto_reorden, stock_seguridad, lote):

    # [X] Validacion de lote con valores positivos

    if lote <= 0:
        raise ValueError("El lote no puede tener valores igual o menores a 0")

    criterios = estado_producto(stock, punto_reorden, stock_seguridad)

    if criterios == "CRITICO":
        cantidad = lote + (stock_seguridad - stock)
    elif criterios == "REPONER":
        cantidad = lote
    else:
        cantidad = 0

    return cantidad


# ---------------------------------------------------------------------
# PARTE 4 - Analizar TODO el inventario
# Recibe 4 listas paralelas (una posición por producto) y un lote común.
# Devuelve una LISTA con el estado de cada producto, en el mismo orden.
# Debes usar punto_reorden() y estado_producto().
# Validación: listas de distinta longitud -> raise ValueError
#             listas vacías -> raise ValueError
# ---------------------------------------------------------------------
def analizar_inventario(stocks, demandas, lead_times, stocks_seguridad):

    # [X] Validacion de listas con misma longitud
    # [X] Validacion de listas vacias
    
    if ((len(stocks) != len(demandas) or (len(demandas) != len(lead_times)) or (len(lead_times) != len(stocks_seguridad)))):
        raise ValueError("Las listas deben tener la misma longitud")
    if (len(stocks) == 0 or len(demandas) == 0 or len(lead_times) == 0 or len(stocks_seguridad) == 0):
            raise ValueError("Las listas no pueden estar vacias")
    
    estado = []
    
    for i in range(len(stocks)):
        pr = punto_reorden(demandas[i], lead_times[i] ,stocks_seguridad[i])
        criterio = estado_producto(stocks[i], pr, stocks_seguridad[i])

        estado.append(criterio)

    return estado

# ---------------------------------------------------------------------
# PARTE 5 - Contar productos en un estado
# contar_estado(["OK", "CRITICO", "OK"], "OK") -> 2
# Validación: estado distinto de "CRITICO", "REPONER", "OK" -> raise ValueError
# ---------------------------------------------------------------------
def contar_estado(estados, estado):

    # [X] Validacion de estado

    if (estado != "CRITICO" and estado != "REPONER" and estado != "OK"):
        raise ValueError("El estado no puede ser diferente de ['CRITICO', 'REPONER', 'OK']")

    contador = 0

    for i in estados: 
        if i == estado:
            contador += 1

    return contador


# ---------------------------------------------------------------------
# PARTE 6 - Total de unidades a pedir en toda la bodega
# Mismas listas que la Parte 4 + lote común.
# Debes usar punto_reorden() y cantidad_pedir().
# Mismas validaciones de listas que la Parte 4.
# ---------------------------------------------------------------------
def total_a_pedir(stocks, demandas, lead_times, stocks_seguridad, lote):

    # [X] Validacion de listas y longitud con excepcion 

    if ((len(stocks) != len(demandas)) or (len(demandas) != len(lead_times)) or (len(lead_times) != len(stocks_seguridad))):
        raise ValueError("Todos los parametros deben tener la misma longitud menos 'Lote'")
    if (len(stocks) == 0 or len(demandas) == 0 or len(lead_times) == 0 or len(stocks_seguridad) == 0):
        raise ValueError("Las listas no pueden estar vacias")

    acumulador = 0

    for i in range(len(stocks)):

        pr = punto_reorden(demandas[i], lead_times[i], stocks_seguridad[i])
        cantidad = cantidad_pedir(stocks[i], pr, stocks_seguridad[i], lote)

        acumulador += cantidad

    return acumulador


# =====================================================================
# CORRECTOR AUTOMÁTICO - NO MODIFICAR DESDE AQUÍ
# =====================================================================
# Datos de la bodega
productos        = ["aceite", "arroz", "azucar", "fideos", "leche"]
stocks           = [40,       300,     90,       10,       150]
demandas         = [12,       25,      15,       8,        20]   # unid/día
lead_times       = [3,        5,       4,        2,        3]    # días
stocks_seguridad = [12,       40,      20,       16,       30]   # unid
LOTE = 100

aprobados = 0

# Parte 1
assert punto_reorden(12, 3, 12) == 48, "P1: aceite 12*3+12 = 48"
assert punto_reorden(25, 5, 40) == 165, "P1: arroz 25*5+40 = 165"
assert punto_reorden(0, 5, 0) == 0, "P1: todo cero -> 0"
aprobados = aprobados + 1
print("Parte 1 aprobada")

# Parte 2
assert estado_producto(40, 48, 12) == "REPONER", "P2: 40 <= ROP 48 -> REPONER"
assert estado_producto(10, 32, 16) == "CRITICO", "P2: 10 < SS 16 -> CRITICO"
assert estado_producto(300, 165, 40) == "OK", "P2: 300 > 165 -> OK"
assert estado_producto(16, 32, 16) == "REPONER", "P2: stock = SS no es CRITICO"
assert estado_producto(48, 48, 12) == "REPONER", "P2: stock = ROP -> REPONER"
aprobados = aprobados + 1
print("Parte 2 aprobada")

# Parte 3
assert cantidad_pedir(10, 32, 16, LOTE) == 106, "P3: CRITICO -> 100 + (16-10) = 106"
assert cantidad_pedir(40, 48, 12, LOTE) == 100, "P3: REPONER -> 100"
assert cantidad_pedir(300, 165, 40, LOTE) == 0, "P3: OK -> 0"
aprobados = aprobados + 1
print("Parte 3 aprobada")

# Parte 4
esperado = ["REPONER", "OK", "OK", "CRITICO", "OK"]
assert analizar_inventario(stocks, demandas, lead_times, stocks_seguridad) == esperado, \
    "P4: esperado " + str(esperado)
assert analizar_inventario([5], [10], [2], [8]) == ["CRITICO"], "P4: un solo producto"
aprobados = aprobados + 1
print("Parte 4 aprobada")

# Parte 5
assert contar_estado(esperado, "OK") == 3, "P5: 3 productos OK"
assert contar_estado(esperado, "CRITICO") == 1, "P5: 1 producto CRITICO"
assert contar_estado(esperado, "REPONER") == 1, "P5: 1 producto REPONER"
assert contar_estado([], "OK") == 0, "P5: lista vacía -> 0"
aprobados = aprobados + 1
print("Parte 5 aprobada")

# Parte 6
assert total_a_pedir(stocks, demandas, lead_times, stocks_seguridad, LOTE) == 206, \
    "P6: aceite 100 + fideos 106 = 206"
aprobados = aprobados + 1
print("Parte 6 aprobada")

print("PS1:", aprobados, "/6 PARTES APROBADAS")

# ---------------------------------------------------------------------
# PRUEBAS DE ERROR (manuales): descomenta UNA a la vez. TODAS -> ValueError
# ---------------------------------------------------------------------
# punto_reorden(-1, 3, 10)
# punto_reorden(10, -3, 10)
# punto_reorden(10, 3, -10)
# estado_producto(-5, 48, 12)
# estado_producto(40, 10, 12)
# cantidad_pedir(40, 48, 12, 0)
# analizar_inventario([1, 2], [1], [1, 2], [1, 2])
# analizar_inventario([], [], [], [])
# contar_estado(["OK"], "ok")
# total_a_pedir([1, 2], [1, 2], [1], [1, 2], 100)
