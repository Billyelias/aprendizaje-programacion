# =====================================================================
# PRÁCTICA MICROQUIZ 2 (L1-L4) | Bloque B, sábado 5 dic
# MODO QUIZ: en PAPEL, sin ejecutar, sin IA, sin apuntes. 35 min máximo.
# Regla nueva: si dudas entre dos respuestas, TRAZA línea por línea en el
# cuaderno antes de decidir (lección de la P11 de ayer).
# Al terminar: ejecuta, marca ✓/✗ y pégame puntaje + cuáles fallaste.
# =====================================================================

# --- Q1 (L1) ¿Valores de a, b, c?
minutos = 135
a = minutos // 60
b = minutos % 60
c = 7 % 2 == 1

# --- Q2 (L2) ¿True o False?
q2 = not 5 > 3 or 2 > 1

# --- Q3 (L2) ¿True o False?
merma = 0.05
q3 = merma > 0 and not merma >= 0.05

# --- Q4 (L3) ¿Qué devuelve clasificar(50)? ¿Y clasificar(5)?
def clasificar(stock):
    if stock > 10:
        if stock > 100:
            return "EXCESO"
        return "OK"
    return "BAJO"
q4a = clasificar(50)
q4b = clasificar(5)

# --- Q5 (L3) ¿Qué devuelve tarifa(100)?
def tarifa(kg):
    if kg < 100:
        precio = 50
    if kg <= 100:
        precio = 80
    else:
        precio = 120
    return precio
q5 = tarifa(100)

# --- Q6 (L3/L4) ¿Qué pasa con primero_valido([])?
#     a) ValueError   b) IndexError   c) devuelve 0
def primero_valido(lista):
    primero = lista[0]
    if len(lista) == 0:
        raise ValueError("lista vacía")
    return primero
try:
    q6 = primero_valido([])
except ValueError:
    q6 = "ValueError"
except IndexError:
    q6 = "IndexError"

# --- Q7 (L4) ¿Qué valor tiene total?   (ojo con la indentación)
total = 0
for v in [4, 6, 10]:
    total = 0
    total = total + v
q7 = total

# --- Q8 (L4) ¿Qué lista produce?
q8 = []
for i in range(3):
    q8.append(i)
    q8.append(i * 2)

# --- Q9 (L4) ¿Qué valor tiene c9?
dem = [12, 0, 8, 0, 5]
c9 = 0
for i in range(len(dem)):
    if dem[i] == 0:
        c9 = c9 + i

# --- Q10 (L4) ¿Qué lista produce? (i vs elemento)
precios = [10, 20, 30]
q10 = []
for p in precios:
    q10.append(p * 2)
for i in range(len(precios)):
    q10.append(i)

# --- Q11 (L4) ¿Qué valor tiene m? ¿Funciona con [-3, -1, -7]?
def menor(lista):
    m = lista[0]
    for v in lista:
        if v < m:
            m = v
    return m
q11 = menor([-3, -1, -7])

# --- Q12 (L3/L4) ¿Qué devuelve contar(["OK", "ok", "OK"], "OK")?
def contar(lista, buscado):
    n = 0
    for e in lista:
        if e == buscado:
            n = n + 1
    return n
q12 = contar(["OK", "ok", "OK"], "OK")


# =====================================================================
# RESPUESTAS - NO MIRES HASTA TERMINAR EN PAPEL
# =====================================================================
print("Q1 :", a, b, c)
print("Q2 :", q2)
print("Q3 :", q3)
print("Q4 :", q4a, "|", q4b)
print("Q5 :", q5)
print("Q6 :", q6)
print("Q7 :", q7)
print("Q8 :", q8)
print("Q9 :", c9)
print("Q10:", q10)
print("Q11:", q11)
print("Q12:", q12)
