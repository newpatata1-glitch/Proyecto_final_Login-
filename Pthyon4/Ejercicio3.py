def calcular_media(n1, n2, n3):
    return (n1 + n2 + n3) / 3

def mostrar_media(media):
    print(f"La media de los números es: {media}")

# Programa principal
n1 = float(input("Introduce el primer número: "))
n2 = float(input("Introduce el segundo número: "))
n3 = float(input("Introduce el tercer número: "))

media = calcular_media(n1, n2, n3)
mostrar_media(media)
