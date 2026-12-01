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

    if (stock < 0 or punto_reorden < 0):
        raise ValueError("No se permiten numeros negativos")

    if stock <= punto_reorden:
        return 'REPONER'
    else:
        return 'OK'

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
        return 'mañana'
    elif 14 <= hora < 22:
        return 'tarde'
    else:
        return 'noche'
    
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
    if peso_kg <= 0:
        raise ValueError('El peso está por debajo de lo permitido')

    if not (zona == 'Lima' or zona == 'provincia'):
        raise ValueError("La zona no existe")

    if peso_kg <= 100 and zona == 'Lima':
        return 50
    elif peso_kg > 100 and zona == 'Lima':
        return (50 + ((peso_kg - 100) * 0.4))
    elif peso_kg <= 100 and zona == 'provincia':
        return 120
    elif peso_kg > 100 and zona == 'provincia':
        return 120 + ((peso_kg - 100) * 0.9)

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
    if (stock < 0 or punto_reorden < 0 or stock_seguridad < 0 or lote < 0):
        raise ValueError('Los datos no pueden tener valores negativos')
    if stock_seguridad > punto_reorden:
        raise ValueError('El stock de seguridad no puede ser mayor que el ROP')

    if stock < stock_seguridad:
        return lote + (stock_seguridad - stock)
    elif stock <= punto_reorden:
        return lote
    else:
        return 0

# =====================================================================
# CORRECTOR AUTOMÁTICO - NO MODIFICAR DESDE AQUÍ
# =====================================================================
aprobados = 0

# FE1
assert estado_stock(40, 50) == "REPONER", "FE1: stock 40, ROP 50 -> REPONER"
assert estado_stock(50, 50) == "REPONER", "FE1: el límite (stock = ROP) también es REPONER"
assert estado_stock(51, 50) == "OK", "FE1: stock 51, ROP 50 -> OK"
assert estado_stock(0, 0) == "REPONER", "FE1: stock 0, ROP 0 -> REPONER"
aprobados = aprobados + 1
print("FE1 aprobado")

# FE2
assert clasificar_abc(0) == "A", "FE2: 0 -> A"
assert clasificar_abc(80) == "A", "FE2: 80 -> A (límite incluido)"
assert clasificar_abc(80.1) == "B", "FE2: 80.1 -> B"
assert clasificar_abc(95) == "B", "FE2: 95 -> B (límite incluido)"
assert clasificar_abc(95.5) == "C", "FE2: 95.5 -> C"
assert clasificar_abc(100) == "C", "FE2: 100 -> C"
aprobados = aprobados + 1
print("FE2 aprobado")

# FE3
assert turno(6) == "mañana", "FE3: 6 -> mañana"
assert turno(13) == "mañana", "FE3: 13 -> mañana"
assert turno(14) == "tarde", "FE3: 14 -> tarde (límite)"
assert turno(21) == "tarde", "FE3: 21 -> tarde"
assert turno(22) == "noche", "FE3: 22 -> noche (límite)"
assert turno(0) == "noche", "FE3: 0 -> noche"
assert turno(5) == "noche", "FE3: 5 -> noche"
aprobados = aprobados + 1
print("FE3 aprobado")

# FE4
assert costo_flete(80, "Lima") == 50, "FE4: 80 kg Lima -> 50"
assert costo_flete(100, "Lima") == 50, "FE4: 100 kg Lima -> 50 (límite)"
assert abs(costo_flete(150, "Lima") - 70) < 0.001, "FE4: 150 kg Lima -> 50 + 50*0.40 = 70"
assert costo_flete(100, "provincia") == 120, "FE4: 100 kg provincia -> 120"
assert abs(costo_flete(200, "provincia") - 210) < 0.001, "FE4: 200 kg provincia -> 120 + 100*0.90 = 210"
aprobados = aprobados + 1
print("FE4 aprobado")

# FE5
assert cantidad_a_pedir(10, 60, 20, 100) == 110, "FE5: stock 10 < SS 20 -> 100 + 10 = 110"
assert cantidad_a_pedir(20, 60, 20, 100) == 100, "FE5: stock = SS (no es menor) y <= ROP -> 100"
assert cantidad_a_pedir(60, 60, 20, 100) == 100, "FE5: stock = ROP -> 100"
assert cantidad_a_pedir(61, 60, 20, 100) == 0, "FE5: stock > ROP -> 0"
aprobados = aprobados + 1
print("FE5 aprobado")

print("L3:", aprobados, "/5 FINGER EXERCISES APROBADOS")

# ---------------------------------------------------------------------
# PRUEBAS DE ERROR (manuales): descomenta UNA línea a la vez, ejecuta,
# confirma que sale ValueError con tu mensaje, y vuelve a comentarla.
# ---------------------------------------------------------------------
# estado_stock(-1, 50)
# clasificar_abc(101)
# turno(24)
# costo_flete(0, "Lima")
# costo_flete(50, "Cusco")
# cantidad_a_pedir(10, 15, 20, 100)
