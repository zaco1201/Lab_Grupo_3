# Función para contar caracteres totales (incluyendo espacios)
def contar_caracteres(texto):
    return len(texto)

# Función para contar caracteres sin espacios
def contar_sin_espacios(texto):
    return len(texto.replace(" ", ""))

# Función para contar palabras
def contar_palabras(texto):
    return len(texto.split())

# Función para contar vocales
def contar_vocales(texto):
    vocales = "aeiouAEIOU"
    contador = 0
    for letra in texto:
        if letra in vocales:
            contador += 1
    return contador

# Nueva función: contar letras mayúsculas
def contar_mayusculas(texto):
    contador = 0
    for letra in texto:
        if letra.isupper():
            contador += 1
    return contador

# Programa principal con menú
while True:
    print("\n--- MENÚ ---")
    print("1. Contar caracteres (con espacios)")
    print("2. Contar caracteres (sin espacios)")
    print("3. Contar palabras")
    print("4. Contar vocales")
    print("5. Contar letras mayúsculas")
    print("6. Salir")

    opcion = input("Seleccione una opción (1-6): ")

    # Opción para salir del programa
    if opcion == "6":
        print("¡Hasta luego!")
        break

    # Pedimos el texto solo si no quiere salir
    texto = input("Ingrese un texto: ")

    # Evaluamos la opción elegida
    if opcion == "1":
        print("Caracteres totales:", contar_caracteres(texto))
    elif opcion == "2":
        print("Caracteres sin espacios:", contar_sin_espacios(texto))
    elif opcion == "3":
        print("Cantidad de palabras:", contar_palabras(texto))
    elif opcion == "4":
        print("Cantidad de vocales:", contar_vocales(texto))
    elif opcion == "5":
        print("Cantidad de letras mayúsculas:", contar_mayusculas(texto))
    else:
        print("Opción inválida, intente de nuevo.")
