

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