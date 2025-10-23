def introducir_dinero(dinero, cantidad):
    return dinero + cantidad

def sacar_dinero(dinero, cantidad):
    return dinero - cantidad

def sumar_intereses(dinero, porcentaje):
    return dinero + dinero * porcentaje

dinero = 0
dinero = introducir_dinero(dinero, 50)
dinero = sacar_dinero(dinero, 30)
dinero = sumar_intereses(dinero, 0.1)
print('Dinero actual:', dinero)
