#Definición de la función
def factorial(n):
    #Caso base: 0! = 1
    if n == 0:
        return 1
    #Caso recursivo: n! = n * (n-1)!
    return n * factorial(n - 1)

#Programa principal
numero_usuario = int(input("Por favor, ingrese un número entero no negativo: "))
while numero_usuario < 0:
    numero_usuario = int(input("El número no puede ser negativo. Ingrese nuevamente: "))

for i in range(1, numero_usuario + 1):
    print(f"El factorial de {i} es {factorial(i)}")
