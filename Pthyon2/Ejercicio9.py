dinero = 0  # definimos la variable global

def introducir_dinero(cantidad):
    global dinero
    dinero = dinero + cantidad

def sacar_dinero(cantidad):
    global dinero
    dinero = dinero - cantidad
    return dinero

def sumar_intereses():
    global dinero
    dinero = dinero + dinero * 0.1  # suma un 10% de intereses

# Uso del programa
introducir_dinero(50)
sacar_dinero(30)
sumar_intereses()
print('Dinero actual:', dinero)
