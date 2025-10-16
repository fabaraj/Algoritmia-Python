"""
10.	Escribir un programa que pregunte el nombre completo del usuario en la consola y después muestre por pantalla el nombre completo del usuario tres veces: una con todas las letras minúsculas, otra con todas las letras mayúsculas y otra solo con la primera letra del nombre y de los apellidos en mayúscula.
"""
nombre_completo = input("Ingrese nombre completo: ")
minuscula = (nombre_completo.lower())
mayuscula = (nombre_completo.upper())
normal = (nombre_completo.title())
print(f"{minuscula}'\n' {mayuscula}'\n' {normal}")