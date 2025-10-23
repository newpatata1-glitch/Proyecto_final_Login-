dinero = 0  # variable global

def introducir_dinero(cantidad):
    global dinero  # avisamos que vamos a usar la variable global
    dinero = dinero + cantidad  # sumamos la cantidad al dinero actual

def sacar_dinero(cantidad):
    global dinero  # igual aquí
    dinero = dinero - cantidad  # restamos la cantidad
    return dinero

introducir_dinero(50)
sacar_dinero(20)
print('Dinero actual en la caja:', dinero)
