


def proyectar_stock(stock_inicial, demanda_diaria, dias):

    if (stock_inicial < 0 or demanda_diaria < 0 or dias < 0):
        raise ValueError("Los paramentros no puedes ser menores que 0")

    stock_final = []

    for i in range(dias):
        if stock_inicial - demanda_diaria >= 0:

            resultado = stock_inicial - demanda_diaria
            stock_inicial = resultado
        else:
            resultado = 0

        stock_final.append(resultado)

    return stock_final


print(proyectar_stock(100, 30, 5))

assert proyectar_stock(0, 50, 1)

from ps1_inventario import punto_reorden, estado_producto


def analizar_inventario(stocks, demandas, lead_times, stocks_seguridad):

    # [X] Validacion de listas con misma longitud
    # [X] Validacion de listas vacias
    
    if ((len(stocks) != len(demandas) or (len(demandas) != len(lead_times)) or (len(lead_times) != (len(stocks_seguridad))))):
        raise ValueError("Las listas deben tener la misma longitud")
    if (len(stocks) == 0 or len(demandas) == 0 or len(lead_times) == 0 or len(stocks_seguridad) == 0):
            raise ValueError("Las listas no pueden estar vacias")
    
    estado = []
    
    for i in range(len(stocks)):
        pr = punto_reorden(demandas[i], lead_times[i] ,stocks_seguridad[i])
        criterio = estado_producto(stocks[i], pr, stocks_seguridad[i])

        estado.append(criterio)

    return estado


print(analizar_inventario([0, 120, 90], [80, 100, 60], [2, 5, 3], [20, 35, 15]))

print(1000 % 24)


x = 150
p3 = 0 <= x and x <= 180
print(p3)

def suma(lista):
    t = 0
    for v in lista:
        t = t + v
        return t
p7 = suma([5, 5, 5])
print(p7)

minutos = 135
a = minutos // 60
b = minutos % 60
c = 7 % 2 == 1
print(b)


def dias_cobertura(stock, demanda_diaria):

    if stock < 0:
        raise ValueError("El stock no puede ser menor que 0")
    if demanda_diaria <= 0:
        raise ValueError("La demanda diaria deber tener valores mayores a 0")

    dias = stock // demanda_diaria

    return dias

print(dias_cobertura(50, 8))

def contar_criterios(stocks, stocks_seguridad):
    if (len(stocks) != len(stocks_seguridad)):
        raise ValueError("Las listas deben tener la misma longitud")

    contador = 0

    for i in range(len(stocks)):
        if stocks[i] < stocks_seguridad[i]:
            contador += i

    return contador

print(contar_criterios([5, 50, 15], [10, 10, 20]))

interruptor = False

if interruptor:
    print('algo')
else:
    print('algoo')

mayor = (2 < 3)
print(mayor)

boleano = True

print(not boleano)


lista = [8, 10, 2, 7, 6, 4, 1, 3, 5, 9]

contador = 0
acumulador = 0

for i in range(len(lista)):
    if lista[i] <= 5:
        contador += 1
        acumulador += lista[i]

print(contador, acumulador)


#numero = int(input())
digitos = 1
#x = numero

while x >= 10:
    digitos += 1
    x = x//10
print(digitos)

#texto = str(input())
letras = 1
#t = texto

n = 5

c = 5 * (5 + 1) // 2
print(c)

f = int(input())
ant, sig = 0, 1

while sig <= f:
    ant, sig = sig, ant + sig
print(ant, sig)