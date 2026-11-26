# Trabajo Práctico - Unidad 9: Manejo de archivos
# Programa que lee, procesa y guarda productos en productos.txt

NOMBRE_ARCHIVO = "productos.txt"


# ---------------------------------------------------------------
# Actividades 2 y 4: leer el archivo y cargar la lista de diccionarios
# ---------------------------------------------------------------
def cargar_productos():
    """Lee productos.txt y devuelve una lista de diccionarios."""
    productos = []
    try:
        with open(NOMBRE_ARCHIVO, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                linea = linea.strip()
                if linea == "":          # se saltean las líneas vacías
                    continue
                datos = linea.split(",")
                if len(datos) != 3:      # línea mal formada
                    print(f"Línea ignorada (formato incorrecto): {linea}")
                    continue
                nombre, precio, cantidad = datos
                try:
                    producto = {
                        "nombre": nombre,
                        "precio": float(precio),
                        "cantidad": int(cantidad),
                    }
                    productos.append(producto)
                except ValueError:
                    print(f"Línea ignorada (precio o cantidad inválidos): {linea}")
    except FileNotFoundError:
        print(f"No se encontró '{NOMBRE_ARCHIVO}'. Se empezará con una lista vacía.")
    return productos


def mostrar_productos(productos):
    """Muestra los productos con el formato pedido."""
    if len(productos) == 0:
        print("No hay productos cargados.")
        return
    for p in productos:
        print(f"Producto: {p['nombre']} | Precio: ${p['precio']} | Cantidad: {p['cantidad']}")


# ---------------------------------------------------------------
# Actividad 3: agregar un producto desde teclado (modo 'a')
# ---------------------------------------------------------------
def pedir_producto():
    """Pide los datos de un producto al usuario y los valida."""
    nombre = input("Nombre: ").strip()
    while nombre == "" or "," in nombre:
        print("El nombre no puede estar vacío ni contener comas.")
        nombre = input("Nombre: ").strip()

    while True:
        try:
            precio = float(input("Precio (usar punto decimal): ").strip())
            if precio < 0:
                print("El precio no puede ser negativo.")
                continue
            break
        except ValueError:
            print("Precio inválido. Ejemplo: 120.5")

    while True:
        try:
            cantidad = int(input("Cantidad: ").strip())
            if cantidad < 0:
                print("La cantidad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Cantidad inválida. Debe ser un número entero.")

    return {"nombre": nombre, "precio": precio, "cantidad": cantidad}


def agregar_producto(productos):
    """Agrega un producto a la lista y lo añade al final del archivo sin borrar lo existente."""
    print("\n--- Agregar producto ---")
    nuevo = pedir_producto()
    productos.append(nuevo)
    with open(NOMBRE_ARCHIVO, "a", encoding="utf-8") as archivo:
        archivo.write(f"{nuevo['nombre']},{nuevo['precio']},{nuevo['cantidad']}\n")
    print(f"Producto '{nuevo['nombre']}' agregado.")


# ---------------------------------------------------------------
# Actividad 5: buscar producto por nombre
# ---------------------------------------------------------------
def buscar_producto(productos):
    """Busca un producto por nombre (sin distinguir mayúsculas)."""
    nombre_buscado = input("\nIngrese el nombre del producto a buscar: ").strip().lower()
    for p in productos:
        if p["nombre"].lower() == nombre_buscado:
            print("Producto encontrado:")
            print(f"Producto: {p['nombre']} | Precio: ${p['precio']} | Cantidad: {p['cantidad']}")
            return
    print("Error: el producto no existe.")


# ---------------------------------------------------------------
# Actividad 6: guardar la lista completa sobrescribiendo el archivo (modo 'w')
# ---------------------------------------------------------------
def guardar_productos(productos):
    """Sobrescribe productos.txt con todos los productos de la lista."""
    with open(NOMBRE_ARCHIVO, "w", encoding="utf-8") as archivo:
        for p in productos:
            archivo.write(f"{p['nombre']},{p['precio']},{p['cantidad']}\n")
    print(f"Se guardaron {len(productos)} productos en '{NOMBRE_ARCHIVO}'.")


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
def main():
    productos = cargar_productos()

    print("=== Productos actuales ===")
    mostrar_productos(productos)

    # Se permite agregar más de un producto
    while True:
        respuesta = input("\n¿Desea agregar un producto? (s/n): ").strip().lower()
        if respuesta == "s":
            agregar_producto(productos)
        elif respuesta == "n":
            break
        else:
            print("Responda 's' o 'n'.")

    # Se permite buscar más de una vez
    while True:
        buscar_producto(productos)
        respuesta = input("¿Desea buscar otro producto? (s/n): ").strip().lower()
        if respuesta != "s":
            break

    guardar_productos(productos)

    print("\n=== Lista final de productos ===")
    mostrar_productos(productos)


if __name__ == "__main__":
    main()
