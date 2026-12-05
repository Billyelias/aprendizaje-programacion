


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