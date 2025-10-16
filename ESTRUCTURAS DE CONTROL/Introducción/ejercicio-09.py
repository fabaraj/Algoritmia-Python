"""
9.	Escribir un programa que pregunte el nombre del usuario en la consola y después muestre por pantalla "<NOMBRE> tiene <n> letras", donde <NOMBRE> es el nombre de usuario en mayúsculas y <n> es el número de letras que tiene el nombre.
•	Objetivo: Manipulación de cadenas (.upper(), len()).
"""
nombre = input("¿Cuál es tu nombre? ")

nombre_mayus = nombre.upper()
cantidad_letras = len(nombre)

print(f"{nombre_mayus} tiene {cantidad_letras} letras")