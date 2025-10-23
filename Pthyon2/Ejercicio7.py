def multiplica_por_cinco(n):
    return n * 5
teclado = input('Dime un numero del 1 al 10 ')
numero = int(teclado)
print('El número es ' + str(numero))
print('Su doble es ' + str(numero*2))
print('Multiplicado por 5 es ' + str(multiplica_por_cinco(numero)))
