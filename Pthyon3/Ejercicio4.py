def permiso(edad):
    if edad < 18:
        respuesta = "Es usted menor de edad"
    else:
        respuesta = "Es usted mayor de edad"
    return respuesta

def pantalla(valor):
    print(valor)

edad = int(input("¿Cuántos años tiene? "))
mensaje = permiso(edad)
pantalla(mensaje)
