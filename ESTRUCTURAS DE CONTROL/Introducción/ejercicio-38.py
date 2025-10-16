"""
38. Escribir un programa que lea un entero positivo n, introducido por el usuario, y después
muestre en pantalla la suma de todos los enteros desde 1 hasta n. La suma de los n
primeros enteros positivos puede ser calculada con la fórmula: suma = n * (n + 1) / 2.
"""
n = int(input("Ingrese un entero positivo n: "))
suma = n * (n + 1) // 2
print("La suma de los enteros desde 1 hasta", n, "es:", suma)