""""
40. El hotel “La Granja” requiere determinar lo que le debe cobrar a un huésped por su
estancia en una de sus habitaciones. El programa debe leer el precio por noche y el
número de noches de estancia.
"""
precio_por_noche = float(input("Ingrese el precio por noche: "))
numero_noches = int(input("Ingrese el número de noches de estancia: "))
costo_total = precio_por_noche * numero_noches
print("El costo total de la estancia es:", costo_total)