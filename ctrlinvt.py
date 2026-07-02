# -----------------------------------------
#   Sistema de Control de Inventario
# -----------------------------------------

inventario = {}

def agregar_producto():
    codigo = input("Ingrese el código del producto: ")
    nombre = input("Ingrese el nombre del producto: ")
    cantidad = int(input("Ingrese la cantidad inicial: "))
    precio = float(input("Ingrese el precio unitario: "))

    inventario[codigo] = {
        "nombre": nombre,
        "cantidad": cantidad,
        "precio": precio
    }
    print("Producto agregado exitosamente.\n")

def mostrar_inventario():
    if not inventario:
        print("El inventario está vacío.\n")
        return

    print("\n--- Inventario Actual ---")
    for codigo, datos in inventario.items():
        print(f"Código: {codigo}")
        print(f"  Nombre: {datos['nombre']}")
        print(f"  Cantidad: {datos['cantidad']}")
        print(f"  Precio: ${datos['precio']:.2f}")
        print("---------------------------")
    print()

def actualizar_cantidad():
    codigo = input("Ingrese el código del producto: ")
    if codigo in inventario:
        nueva_cantidad = int(input("Ingrese la nueva cantidad: "))
        inventario[codigo]["cantidad"] = nueva_cantidad
        print("Cantidad actualizada.\n")
    else:
        print("El producto no existe.\n")

def eliminar_producto():
    codigo = input("Ingrese el código del producto a eliminar: ")
    if codigo in inventario:
        del inventario[codigo]
        print("Producto eliminado.\n")
    else:
        print("El producto no existe.\n")

def menu():
    while True:
        print("===== CONTROL DE INVENTARIO =====")
        print("1. Agregar producto")
        print("2. Mostrar inventario")
        print("3. Actualizar cantidad")
        print("4. Eliminar producto")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            mostrar_inventario()
        elif opcion == "3":
            actualizar_cantidad()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida.\n")

menu()
