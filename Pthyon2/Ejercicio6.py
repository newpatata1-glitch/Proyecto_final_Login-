def CalculaIVA(numero):
    iva = numero * 0.21
    return iva

def total_con_iva(precio):
    return precio + CalculaIVA(precio)

teclado = input('Dime un precio sin IVA ')
numero = int(teclado)
resultado = CalculaIVA(numero)
print('El IVA es ')
print(resultado)

total = total_con_iva(numero)
print('Total con IVA: ', total)
