# =====================================================================
# L5 - DICCIONARIOS | Semana 2 | Finger exercises (FE)
# Reglas: sin IA, sin internet. Puedes releer la lectura L5 y tus archivos.
# Antes de cada FE: copia sus "raise" como comentarios # [ ] y márcalos.
# Antes de enviarme: checklist de cierre (sin prints sueltos, mensajes
# correctos, TODAS las pruebas de error corridas). Si llega con E5, vuelve.
# Meta: "L5: 5 /5 FINGER EXERCISES APROBADOS" + 7 pruebas de error.
# NO MODIFIQUES EL CORRECTOR.
# =====================================================================


# ---------------------------------------------------------------------
# FE1 - Consultar stock de un producto
# Devuelve el stock del producto pedido.
# Validación: producto que no existe en el inventario -> raise ValueError
# ---------------------------------------------------------------------
def stock_de(inventario, producto):
    pass


# ---------------------------------------------------------------------
# FE2 - Stock total de la bodega (ACUMULADOR sobre un diccionario)
# Devuelve la suma de todas las unidades del inventario.
# Inventario vacío {} -> devuelve 0 (es válido).
# Prohibido sum().
# ---------------------------------------------------------------------
def stock_total(inventario):
    pass


# ---------------------------------------------------------------------
# FE3 - Productos a reponer
# Devuelve una LISTA con los NOMBRES de los productos cuyo stock es
# menor o igual al punto de reorden (común para todos).
# Validación: punto_reorden negativo -> raise ValueError
# ---------------------------------------------------------------------
def productos_a_reponer(inventario, punto_reorden):
    pass


# ---------------------------------------------------------------------
# FE4 - Registrar una venta (MODIFICA el diccionario)
# Resta la cantidad vendida del stock del producto y devuelve el
# inventario actualizado.
# Validación: producto inexistente -> raise ValueError
#             cantidad <= 0 -> raise ValueError
#             cantidad mayor que el stock disponible -> raise ValueError
# ---------------------------------------------------------------------
def registrar_venta(inventario, producto, cantidad):
    pass


# ---------------------------------------------------------------------
# FE5 - Resumen de estados (diccionario como CONTADOR)
# Recibe una lista de estados ("OK", "REPONER", "CRITICO") y devuelve un
# diccionario con cuántas veces aparece cada estado que SÍ aparece.
# Ejemplo: ["OK", "CRITICO", "OK"] -> {"OK": 2, "CRITICO": 1}
# Lista vacía -> {}
# ---------------------------------------------------------------------
def resumen_estados(estados):
    pass


# =====================================================================
# CORRECTOR AUTOMÁTICO - NO MODIFICAR DESDE AQUÍ
# =====================================================================
def nuevo_inv():
    return {"aceite": 40, "arroz": 300, "azucar": 90, "fideos": 10}

aprobados = 0

# FE1
assert stock_de(nuevo_inv(), "arroz") == 300, "FE1: arroz -> 300"
assert stock_de(nuevo_inv(), "fideos") == 10, "FE1: fideos -> 10"
aprobados = aprobados + 1
print("FE1 aprobado")

# FE2
assert stock_total(nuevo_inv()) == 440, "FE2: 40+300+90+10 = 440"
assert stock_total({}) == 0, "FE2: inventario vacío -> 0"
assert stock_total({"x": 5}) == 5, "FE2: un producto -> 5"
aprobados = aprobados + 1
print("FE2 aprobado")

# FE3
assert productos_a_reponer(nuevo_inv(), 50) == ["aceite", "fideos"], "FE3: ROP 50 -> ['aceite', 'fideos']"
assert productos_a_reponer(nuevo_inv(), 40) == ["aceite", "fideos"], "FE3: 40 <= 40 también repone"
assert productos_a_reponer(nuevo_inv(), 5) == [], "FE3: ninguno -> []"
aprobados = aprobados + 1
print("FE3 aprobado")

# FE4
inv = nuevo_inv()
assert registrar_venta(inv, "arroz", 50)["arroz"] == 250, "FE4: 300 - 50 = 250"
assert inv["arroz"] == 250, "FE4: el inventario original debe quedar actualizado"
assert registrar_venta(nuevo_inv(), "fideos", 10)["fideos"] == 0, "FE4: vender todo -> 0"
assert registrar_venta(nuevo_inv(), "aceite", 1)["arroz"] == 300, "FE4: los demás no cambian"
aprobados = aprobados + 1
print("FE4 aprobado")

# FE5
assert resumen_estados(["OK", "CRITICO", "OK"]) == {"OK": 2, "CRITICO": 1}, "FE5: ejemplo del enunciado"
assert resumen_estados(["REPONER"]) == {"REPONER": 1}, "FE5: un solo estado"
assert resumen_estados([]) == {}, "FE5: lista vacía -> {}"
aprobados = aprobados + 1
print("FE5 aprobado")

print("L5:", aprobados, "/5 FINGER EXERCISES APROBADOS")

# ---------------------------------------------------------------------
# PRUEBAS DE ERROR (manuales): descomenta UNA a la vez. TODAS -> ValueError
# ---------------------------------------------------------------------
# stock_de(nuevo_inv(), "leche")
# productos_a_reponer(nuevo_inv(), -1)
# registrar_venta(nuevo_inv(), "leche", 5)
# registrar_venta(nuevo_inv(), "arroz", 0)
# registrar_venta(nuevo_inv(), "arroz", -3)
# registrar_venta(nuevo_inv(), "fideos", 11)
# stock_de({}, "arroz")
