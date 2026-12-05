# =====================================================================
# PRÁCTICA MICROQUIZ 1 (L1-L4) | Bloque B, viernes 4 dic
# MODO QUIZ: en PAPEL, sin ejecutar, sin IA, sin apuntes. 40 min máximo.
# 1) Escribe en el cuaderno tu respuesta a cada pregunta.
# 2) Recién al final, ejecuta este archivo para comprobar (las respuestas
#    se imprimen al final). Marca cada una como ✓ o ✗.
# 3) Pégame tu puntaje y cuáles fallaste.
# El microquiz del domingo es del MISMO estilo, con otros números.
# =====================================================================

# --- P1 (L1: operadores) ¿Qué valores tienen a, b y c?
piezas = 1000
por_caja = 24
a = piezas // por_caja
b = piezas % por_caja
c = piezas / 8

# --- P2 (L2: lógica) ¿True o False?
stock = 0
rop = 50
p2 = stock >= 0 and stock <= rop or stock > 100

# --- P3 (L2: precedencia) ¿True o False? (cuidado: es el error clásico)
x = 150
p3 = 0 <= x and x <= 100

# --- P4 (L3: orden de condiciones) ¿Qué devuelve nivel(85)? ¿Y nivel(40)?
def nivel(oee):
    if oee >= 60:
        return "Aceptable"
    elif oee >= 85:
        return "Clase mundial"
    else:
        return "Bajo"
p4a = nivel(85)
p4b = nivel(40)

# --- P5 (L3: límites) ¿Qué devuelve turno(14)? ¿Y turno(6)?
def turno(h):
    if 6 < h <= 14:
        return "mañana"
    elif 14 < h <= 22:
        return "tarde"
    else:
        return "noche"
p5a = turno(14)
p5b = turno(6)

# --- P6 (L4: acumulador) ¿Qué valor tiene total?
total = 0
for v in [10, 20, 30]:
    total = total + v
    total = total * 2
p6 = total

# --- P7 (L4: error típico) ¿Qué devuelve suma([5, 5, 5])?
def suma(lista):
    t = 0
    for v in lista:
        t = t + v
        return t
p7 = suma([5, 5, 5])

# --- P8 (L4: range) ¿Qué lista produce?
p8 = []
for i in range(1, 4):
    p8.append(i * 10)

# --- P9 (L4: contador con condición) ¿Qué valor tiene c?
c9 = 0
for d in [30, 45, 45, 60, 20]:
    if d >= 45:
        c9 = c9 + 1
p9 = c9

# --- P10 (L4: máximo) ¿Qué devuelve mayor([-5, -2, -9])? ¿Por qué es
#     peligroso empezar con m = 0?
def mayor(lista):
    m = 0
    for v in lista:
        if v > m:
            m = v
    return m
p10 = mayor([-5, -2, -9])

# --- P11 (L3: validación) ¿Qué pasa con estado(-5, 50)?
#     a) devuelve "REPONER"  b) ValueError  c) devuelve "OK"
def estado(s, r):
    if s < 0 and r < 0:
        raise ValueError("negativos")
    if s <= r:
        return "REPONER"
    return "OK"
try:
    p11 = estado(-5, 50)
except ValueError:
    p11 = "ValueError"

# --- P12 (L4: listas paralelas) ¿Qué lista produce?
prod = ["A", "B", "C"]
stk  = [5, 50, 15]
ss   = [10, 10, 10]
p12 = []
for i in range(len(prod)):
    if stk[i] < ss[i]:
        p12.append(prod[i])


# =====================================================================
# RESPUESTAS - NO MIRES HASTA TERMINAR EN PAPEL
# =====================================================================
print("P1 :", a, b, c)
print("P2 :", p2)
print("P3 :", p3)
print("P4 :", p4a, "|", p4b)
print("P5 :", p5a, "|", p5b)
print("P6 :", p6)
print("P7 :", p7)
print("P8 :", p8)
print("P9 :", p9)
print("P10:", p10)
print("P11:", p11)
print("P12:", p12)

# fin de practica
