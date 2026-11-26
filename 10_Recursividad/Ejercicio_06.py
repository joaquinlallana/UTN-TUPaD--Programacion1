#Definición de la función
def suma_digitos(n):
    #Caso base: un número de un solo dígito es la suma de sus dígitos
    if n < 10:
        return n
    #Caso recursivo: último dígito (n % 10) + suma de los demás (n // 10)
    return n % 10 + suma_digitos(n // 10)

#Programa principal
numero_usuario = int(input("Por favor, ingrese un número entero positivo: "))
while numero_usuario < 0:
    numero_usuario = int(input("El número no puede ser negativo. Ingrese nuevamente: "))

print(f"La suma de los dígitos de {numero_usuario} es {suma_digitos(numero_usuario)}")
