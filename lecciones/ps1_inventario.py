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
#   Este programa mejora la decision de cuanto, cuando y que pedir en que momento, de acuerdo a la temporada de venta y a la demanda
#   de los productos, esta decision la toma el bodeguero, nadie mas que el, el programa le ayuda a tomar la decision en base a calculos
#   y estimaciones de acuerdo a los datos proporcionados por el bodeguero, el programa ayuda al bodeguero a decidir que hacer y el 
#   bodeguero toma la decision en la vida real
#  
# P2. ¿Qué paso del proceso actual del encargado sobra o se puede eliminar?
#   La revision de los productos, esto de puede manerjar con programas que sabe calculan las entradas y salidas de cada producto, asi 
#   como fechas de entrada y salida, fechas de vencimiento etc. POdemos eliminar la revision al 'ojo' y mejorarla con un programa o stock
#   de inventario que lo calcula mas rapidamente.
#
# P3. ¿Qué COSTO reduce? Nombra 2 costos concretos (en soles o en horas).
#   Se pueden reducir costos en en mermas como productos vencidos o productos faltantes en el dia de venta, en este caso consideramos costos
#   en soles. Tambien podria reducir el trabajo del encargado (horas) en la revision a mano de los productos.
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

print(punto_reorden(100, 7, 20))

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

print(estado_producto(15, 80, 20))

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
        raise ValueError("El lote no puede estar vacio")

    criterios = estado_producto(stock, punto_reorden, stock_seguridad)

    if criterios == "CRITICO":
        cantidad = lote + (stock_seguridad - stock)
    elif criterios == "REPONER":
        cantidad = lote
    else:
        cantidad = 0

    return cantidad

print(cantidad_pedir(100, 80, 20, 1))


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
    
    if (len(stocks) != len(demandas) != len(lead_times) != len(stocks_seguridad)):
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


print(contar_estado(["CRITICO", "CRITICO", "OK"], "OK"))

