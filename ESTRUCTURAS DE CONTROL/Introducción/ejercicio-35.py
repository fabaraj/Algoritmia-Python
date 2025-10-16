"""
35. Un estudiante desea saber cuál será su promedio general en la asignatura de algoritmos,
sabiendo que en total son cuatro notas las que se computan (con igual peso).
"""
nota1 = float(input("Ingrese la nota 1: "))
nota2 = float(input("Ingrese la nota 2: "))
nota3 = float(input("Ingrese la nota 3: "))
nota4 = float(input("Ingrese la nota 4: "))

promedio_general = (nota1 + nota2 + nota3 + nota4) / 4


print(f"El promedio general del estudiante es: {promedio_general:.2f}")
