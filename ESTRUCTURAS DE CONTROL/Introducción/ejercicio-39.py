"""
39. Se requiere un programa para determinar el costo que tendrá realizar una llamada
telefónica con base en el tiempo que dura la llamada (en minutos) y en el costo por
minuto (que debe ser ingresado).
"""
tiempo_duracion = float(input("Ingrese la duración de la llamada en minutos: "))
costo_por_minuto = float(input("Ingrese el costo por minuto: "))
costo_total = tiempo_duracion * costo_por_minuto
print("El costo total de la llamada es:", costo_total)