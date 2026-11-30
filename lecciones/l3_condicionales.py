# =====================================================================
# L3 - CONDICIONALES | Semana 1 | Finger exercises (FE)
# Reglas: sin IA, sin buscar en internet, sin apuntes de otra persona.
#         Puedes releer la lectura L3 y tus archivos s1_reorden.py / s1_oee.py.
# Cómo se corrige: ejecuta este archivo. Si al final ves
#         "L3: 5/5 FINGER EXERCISES APROBADOS", terminaste.
#         Si un assert falla, el mensaje te dice qué caso no cumple.
# Registra: hora de inicio, hora de fin y en qué ejercicio te trabaste.
# =====================================================================


# ---------------------------------------------------------------------
# FE1 - Estado del stock
# Devuelve "REPONER" si el stock es menor o igual al punto de reorden,
# y "OK" en caso contrario.
# Validación: si stock o punto_reorden son negativos -> raise ValueError
# ---------------------------------------------------------------------
def estado_stock(stock, punto_reorden):

    if stock <= punto_reorden:
        return 'REPONER'
    else:
        return 'OK'

print(estado_stock(50, 25))

# ---------------------------------------------------------------------
# FE2 - Clasificación ABC
# Recibe el % acumulado de ventas de un producto (0 a 100).
#   A: hasta 80 (incluido)
#   B: más de 80 y hasta 95 (incluido)
#   C: más de 95 y hasta 100
# Validación: fuera de 0-100 -> raise ValueError
# Pista de diseño: el ORDEN de los if/elif importa.
# ---------------------------------------------------------------------
def clasificar_abc(pct_acumulado):
    if not 0 <= pct_acumulado <= 100:
        raise ValueError("El valor esta fuera del rango [0-100]")

    if pct_acumulado > 95:
        return 'C'
    elif pct_acumulado > 80:
        return 'B'
    else:
        return 'A'

print(clasificar_abc(100))


# ---------------------------------------------------------------------
# FE3 - Turno de planta
#   "mañana": desde las 6 hasta antes de las 14
#   "tarde" : desde las 14 hasta antes de las 22
#   "noche" : el resto (22 a 23 y 0 a 5)
# Validación: hora fuera de 0-23 -> raise ValueError
# ---------------------------------------------------------------------
def turno(hora):
    if not 0 <= hora <= 23:
        raise ValueError('La hora esta fuera del rango permitido [0-23 horas]')

    if 6 <= hora < 14:
        return 'manana'
    elif 14 <= hora < 22:
        return 'tarde'
    else:
        return 'noche'
    
print(turno(1))


# ---------------------------------------------------------------------
# FE4 - Costo de flete (S/)
# zona "Lima":      hasta 100 kg -> S/ 50 fijo
#                   más de 100 kg -> S/ 50 + S/ 0.40 por cada kg sobre 100
# zona "provincia": hasta 100 kg -> S/ 120 fijo
#                   más de 100 kg -> S/ 120 + S/ 0.90 por cada kg sobre 100
# Validación: peso <= 0 -> raise ValueError
#             zona distinta de "Lima" o "provincia" -> raise ValueError
# ---------------------------------------------------------------------
def costo_flete(peso_kg, zona):
    if not 0 < peso_kg:
        raise ValueError('El peso esta por debajo de lo permitido')

    if peso_kg <= 100 and zona == 'Lima':
        return 50
    elif peso_kg > 100 and zona == 'Lima':
        return (50 + ((peso_kg - 100) * 0.4))
    elif peso_kg <= 100 and zona == 'provincia':
        return 120
    elif peso_kg > 100 and zona == 'provincia':
        return 120 + ((peso_kg - 100) * 0.9)

print(costo_flete(100, 'Lima'))


# ---------------------------------------------------------------------
# FE5 - Cantidad a pedir (une todo)
#   Si stock < stock_seguridad   -> pedir lote + (stock_seguridad - stock)
#   Si no, y stock <= punto_reorden -> pedir lote
#   Si no                          -> pedir 0
# Validación: cualquier argumento negativo -> raise ValueError
#             stock_seguridad > punto_reorden -> raise ValueError
#             (no tiene sentido físico: el SS forma parte del ROP)
# ---------------------------------------------------------------------
def cantidad_a_pedir(stock, punto_reorden, stock_seguridad, lote):
    if not (stock > 0 and punto_reorden > 0 and stock_seguridad > 0 and lote > 0):
        raise ValueError('Los datos no puedes tener valores negativos')
    if stock_seguridad > punto_reorden:
        raise ValueError('El stock de seguridad no puede ser mayor que el ROP')

    if stock < stock_seguridad:
        return lote + (stock_seguridad - stock)
    elif not stock <= punto_reorden:
        return lote
    else:
        return 0

print(cantidad_a_pedir(50, 70, 20, 70))
    
