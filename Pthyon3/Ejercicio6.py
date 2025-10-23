def validar(nombre):
    if nombre == "maria" or nombre == "joan":
        respuesta = f"Hola {nombre}, permiso concedido!"
    else:
        respuesta = "Acceso no permitido"
    return respuesta

nombre = input("Dime tu nombre: ")
mensaje = validar(nombre)
print(mensaje)
