"""
Ejercicio 5: Juego de adivinación con historial
Descripción:
Crea una función que simule un juego donde el usuario debe adivinar un número secreto (entre 1 y 100). Guarda cada intento en una lista. Al final, muestra cuántos intentos tomó y la lista de intentos. Usa while para el ciclo del juego y for para mostrar el historial.
"""
import random # Importa el módulo random para generar números aleatorios
def juego_adivinar():
    numero_secreto = random.randint(1, 100)  # Número secreto entre 1 y 100
    intentos = []  # Lista para guardar los intentos del usuario
    adivinado = False  # Bandera para controlar si el número fue adivinado

    print("Numero secreto", numero_secreto)
    print("¡Bienvenido al juego de adivinar el número!")
    print("Adivina el numero secreto entre 1 y 100.\n")
    while adivinado == False: # Mientras no se haya adivinado el número
        intento = int(input("Ingresa tu numero: "))
        intentos.append(intento)  # Agrega el intento a la lista
        if not (intento >= 0 and intento <= 100):
            print("Error: Ingresa un número valido. El número debe estar entre 1 y 100")
            continue
        intento=int(intento)
        intentos.append(intento)
        if intento > 100: # Validación de rango
            print("Numero no valido. El número debe estar entre 1 y 100.")
            if intento < 0:
                print("Numero no valido. El número debe estar entre 1 y 100.")
            continue
        if intento < numero_secreto:
            print("El número secreto es mayor.")
        elif intento > numero_secreto:
            print("El número secreto es menor.")
        else:
            print("¡Correcto! ¡Has adivinado el número!")
            adivinado = True
    print("\n¡Juego terminado!")
    print(f"\nTe tomó {len(intentos)} intentos adivinar el número.")
    print("Historial de intentos: ")
    for i in range(len(intentos)): # Muestra el historial de intentos
        print(f"Intento {i+1}: {intentos[i]}") # Indica el número de intento y el valor
juego_adivinar()