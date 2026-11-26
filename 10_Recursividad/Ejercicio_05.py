#Definición de la función
def es_palindromo(palabra):
    #Caso base: una cadena de 0 o 1 caracteres es palíndromo
    if len(palabra) <= 1:
        return True
    #Si el primer y el último carácter no coinciden, no es palíndromo
    if palabra[0] != palabra[-1]:
        return False
    #Caso recursivo: comparar el interior de la cadena
    return es_palindromo(palabra[1:-1])

#Programa principal
palabra_usuario = input("Por favor, ingrese una palabra sin espacios ni tildes: ").lower()

print(f"¿'{palabra_usuario}' es palíndromo? {es_palindromo(palabra_usuario)}")
