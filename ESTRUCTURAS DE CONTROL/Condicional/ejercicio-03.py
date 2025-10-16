"""
Enunciado: Lea dos números, calcule el cociente de dividir el primero por el segundo. Imprime el conocimiento. Pero recuerde que antes de hacer la división debe evaluar que el divisor no sea igual a cero (0). Porque en este caso debe imprimir "la división no es posible".
"""
#Leer dos números
dividendo = float(input("Ingrese un mumero para el dividendo: "))
divisor = float(input("Ingrese un numero para el divisor: "))
cociente = dividendo / divisor

if divisor == 0:
    print("La división no es posible.")
else:
    print(f"El cociente de la división es: {cociente}")