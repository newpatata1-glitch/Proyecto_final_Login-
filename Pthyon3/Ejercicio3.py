def validar(nombre):
    if nombre == "maria":
        respuesta = "Hola María, permiso concedido!"
    else:
        respuesta = "Acceso no permitido"
    return respuesta

nombre = input("Dime tu nombre: ")
mensaje = validar(nombre)
print(mensaje)
