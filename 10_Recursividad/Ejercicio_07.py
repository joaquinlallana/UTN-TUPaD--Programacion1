#Definición de la función
def contar_bloques(n):
    #Caso base: el nivel con 1 bloque (o 0) suma lo que tiene
    if n <= 1:
        return n
    #Caso recursivo: bloques del nivel actual + bloques de la pirámide de n-1
    return n + contar_bloques(n - 1)

#Programa principal
bloques_usuario = int(input("Por favor, ingrese la cantidad de bloques del nivel más bajo: "))
while bloques_usuario < 1:
    bloques_usuario = int(input("Debe ingresar al menos 1 bloque. Ingrese nuevamente: "))

print(f"Para construir la pirámide se necesitan {contar_bloques(bloques_usuario)} bloques en total.")
