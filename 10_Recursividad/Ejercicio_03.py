#Definición de la función
def potencia(n, m):
    #Caso base: n^0 = 1
    if m == 0:
        return 1
    #Caso recursivo: n^m = n * n^(m-1)
    return n * potencia(n, m - 1)

#Programa principal
base_usuario = int(input("Por favor, ingrese la base: "))
exponente_usuario = int(input("Por favor, ingrese el exponente (entero no negativo): "))
while exponente_usuario < 0:
    exponente_usuario = int(input("El exponente no puede ser negativo. Ingrese nuevamente: "))

print(f"{base_usuario} elevado a {exponente_usuario} es {potencia(base_usuario, exponente_usuario)}")
