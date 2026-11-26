#Definición de la función
def contar_digito(numero, digito):
    #Caso base: número de un solo dígito, vale 1 si coincide con el dígito buscado
    if numero < 10:
        return 1 if numero == digito else 0
    #Caso recursivo: comparar el último dígito y seguir con el resto del número
    return (1 if numero % 10 == digito else 0) + contar_digito(numero // 10, digito)

#Programa principal
numero_usuario = int(input("Por favor, ingrese un número entero positivo: "))
while numero_usuario < 0:
    numero_usuario = int(input("El número no puede ser negativo. Ingrese nuevamente: "))

digito_usuario = int(input("Por favor, ingrese un dígito (entre 0 y 9): "))
while digito_usuario < 0 or digito_usuario > 9:
    digito_usuario = int(input("El dígito debe estar entre 0 y 9. Ingrese nuevamente: "))

apariciones = contar_digito(numero_usuario, digito_usuario)
palabra_veces = "vez" if apariciones == 1 else "veces"
print(f"El dígito {digito_usuario} aparece {apariciones} {palabra_veces} en {numero_usuario}.")
