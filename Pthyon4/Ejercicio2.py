def comprueba(numero):
    if numero < 25:
        respuesta = "La cantidad de azúcar no es adecuada"
    else:
        respuesta = "Alerta sanitaria"
    return respuesta

def gramos_a_kg(gramos):
    return gramos / 1000

gramos = int(input("¿Cuántos gramos de azúcar toma al día? "))
mensaje = comprueba(gramos)
kg = gramos_a_kg(gramos)

print(mensaje)
print(f"Eso equivale a {kg} kg de azúcar.")
