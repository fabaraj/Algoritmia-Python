"""
Ejercicio 1: Gestión de inventario con menú interactivo
Descripción:
Crea una función que gestione un inventario (lista de productos). El usuario puede:
•	Agregar un producto
•	Eliminar un producto
•	Mostrar todos los productos
•	Salir
Usa un bucle while para mantener el menú activo y match para manejar las opciones.
"""
def gestion_inventario():
    # La lista que actúa como nuestro inventario
    inventario = []

    print("SISTEMA DE GESTION DE INVENTARIO")
    while True:
        # 1. Mostrar el menú de opciones
        print("\nMenú de Gestión de Inventario:")
        print("1. Agregar un producto")
        print("2. Eliminar un producto")
        print("3. Mostrar todos los productos")
        print("4. Salir")
        
        # 2. Pedir la opción al usuario
        opcion = input(" Seleccione una opción (1-4): ")

        # 3. Usar 'match' para manejar las opciones
        match opcion:
            case "1":
                # Opción Agregar
                producto = input("Ingrese nombre del producto a agregar: ")
                inventario.append(producto)
                print(f"Producto '{producto}' agregado al inventario.")
            
            case "2":
                # Opción Eliminar
                producto = input("Ingrese nombre del producto a eliminar: ")
                if producto in inventario:
                    inventario.remove(producto)
                    print(f"Producto '{producto}' eliminado del inventario.")
                else:
                    print(f"Error: El producto '{producto}' no se encuentra en el inventario.")
            
            case "3":
                # Opción Mostrar
                print("\nProductos en Inventario")
                if inventario:
                        print(inventario)
                else:
                    print("El inventario está vacío. Agregue productos para empezar.")
                print("------------------------------")
            
            case "4":
                # Opción Salir
                print("Salida del programa de gestión de inventario.")
                break  # Sale del bucle 'while True'
            
            case _:
                # Cualquier otra entrada
                print("Opción no válida. Por favor, ingrese un número del 1 al 4.")

# Llama a la función para iniciar el programa
if __name__ == "__main__":
    gestion_inventario()