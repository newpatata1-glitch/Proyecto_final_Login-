def permiso(edad):
    if edad < 18:
        respuesta = "Es usted menor de edad"
    else:
        respuesta = "Es usted mayor de edad"
    print("Permiso gestionado")
    return respuesta

def mayor(edad):
    if edad > 65:
        return "Usted pertenece a la tercera edad"
    else:
        return "No pertenece a la tercera edad"

edad = int(input("¿Cuántos años tiene? "))
mensaje1 = permiso(edad)
mensaje2 = mayor(edad)

print(mensaje1)
print(mensaje2)
