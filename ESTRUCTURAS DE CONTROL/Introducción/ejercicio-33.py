"""
33. Un instructor desea saber qué porcentaje de hombres y qué porcentaje de mujeres hay en
un grupo de estudiantes. El programa debe leer el número de hombres y el número de
mujeres.
"""
num_hombres = int(input("Ingrese el número de hombres: "))
num_mujeres = int(input("Ingrese el número de mujeres: "))

total_estudiantes = num_hombres + num_mujeres
porcentaje_hombres = (num_hombres / total_estudiantes) * 100
porcentaje_mujeres = (num_mujeres / total_estudiantes) * 100

print(f"El porcentaje de hombres es: {porcentaje_hombres:.2f}%")
print(f"El porcentaje de mujeres es: {porcentaje_mujeres:.2f}%")
