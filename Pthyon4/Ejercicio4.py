def calcular_azucar_consumida(num_latas):
    return num_latas * 39  # gramos por lata

def es_adecuada_cantidad_azucar(azucar_consumida):
    if azucar_consumida <= 25:
        return "La cantidad de azúcar consumida es adecuada."
    else:
        return "El azúcar es demasiado alto. Reduce tu consumo de refrescos."

# Programa principal
num_latas = int(input("Número de latas de refresco al día: "))
azucar = calcular_azucar_consumida(num_latas)
respuesta = es_adecuada_cantidad_azucar(azucar)
print(respuesta)
