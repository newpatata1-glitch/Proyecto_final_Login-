def CalculaIVA(numero):
    iva = numero * 0.21
    return iva

teclado = input('Dime un precio sin IVA ')
numero = int(teclado)
resultado = CalculaIVA(numero)
print('El IVA es ')
print(resultado)
