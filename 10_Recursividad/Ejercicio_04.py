#Definición de la función
def decimal_a_binario(numero):
    #Caso base: 0 y 1 son iguales en binario
    if numero < 2:
        return str(numero)
    #Caso recursivo: el binario de n es el binario de n // 2 seguido del resto n % 2
    return decimal_a_binario(numero // 2) + str(numero % 2)

#Programa principal
numero_usuario = int(input("Por favor, ingrese un número entero positivo: "))
while numero_usuario < 0:
    numero_usuario = int(input("El número no puede ser negativo. Ingrese nuevamente: "))

print(f"El número {numero_usuario} en binario es {decimal_a_binario(numero_usuario)}")
