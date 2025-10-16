"""
Ejercicio 3: Simulador de cajero automático
Descripción:
Crea una función que simule un cajero automático. El usuario tiene un saldo inicial. Puede:
•	Consultar saldo
•	Depositar
•	Retirar
•	Salir
Valida que no se retire más de lo disponible. Usa while para el menú y match para las opciones.
"""
def cajero():
    # Saldo inicial del usuario
    saldo = 1_000_000.00

    while True:
        # 1. Mostrar el menú de opciones
        print("\nMENU DE OPCIONES")
        print("1. Consultar Saldo")
        print("2. Depositar Dinero")
        print("3. Retirar Dinero")
        print("4. Salir")
        
        # 2. Pedir la opción al usuario
        opcion = input("Seleccione una opción (1-4): ")

        # 3. Usar 'match' para manejar las opciones
        match opcion:
            case "1":
                # Opción Consultar Saldo
                print(f"Su saldo actual es: ${saldo:.2f}")
            
            case "2":
                # Opción Depositar
                try:
                    monto_deposito = float(input("Ingrese el monto a depositar: $"))
                    if monto_deposito > 0:
                        saldo += monto_deposito
                        print(f"Depósito exitoso. Su nuevo saldo es: ${saldo:.2f}")
                    else:
                        print("Error: El monto del depósito debe ser positivo.")
                except ValueError:
                    print("Entrada no válida. Por favor, ingrese un número.")
            
            case "3":
                # Opción Retirar
                try:
                    monto_retiro = float(input("Ingrese el monto a retirar: $"))
                    
                    if monto_retiro <= 0:
                        print("Error: El monto del retiro debe ser positivo.")
                    
                    # Validar que no se retire más de lo disponible
                    elif monto_retiro > saldo:
                        print("Fondos insuficientes. No puede retirar más de su saldo actual.")
                        print(f"Su saldo es: ${saldo:.2f}")
                    
                    else:
                        saldo -= monto_retiro
                        print(f"Retiro exitoso de ${monto_retiro:.2f}. Su nuevo saldo es: ${saldo:.2f}")
                
                except ValueError:
                    print("Entrada no válida. Por favor, ingrese un número.")

            case "4":
                # Opción Salir
                print("Gracias por usar el Cajero Automático.")
                break  # Sale del bucle 'while True'
            
            case _:
                # Cualquier otra entrada
                print("Opción no válida. Por favor, ingrese un número del 1 al 4.")

# Llama a la función para iniciar la simulación
if __name__ == "__main__":
    cajero()