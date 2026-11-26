#Definición de la función
def fibonacci(n):
    #Casos base: F(0) = 0 y F(1) = 1
    if n <= 1:
        return n
    #Caso recursivo: F(n) = F(n-1) + F(n-2)
    return fibonacci(n - 1) + fibonacci(n - 2)

#Programa principal
posicion_usuario = int(input("Por favor, ingrese la posición (entero no negativo): "))
while posicion_usuario < 0:
    posicion_usuario = int(input("La posición no puede ser negativa. Ingrese nuevamente: "))

print(f"El valor de la sucesión en la posición {posicion_usuario} es {fibonacci(posicion_usuario)}")

sucesion = [str(fibonacci(i)) for i in range(posicion_usuario + 1)]
print("La sucesión completa es: " + ", ".join(sucesion))
