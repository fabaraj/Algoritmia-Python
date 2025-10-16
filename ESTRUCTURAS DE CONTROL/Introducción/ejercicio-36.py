"""
36. Un estudiante desea saber cuál será su promedio general en las tres asignaturas más
difíciles que cursa (Matemáticas, Física, Química) y cuál será el promedio que obtendrá en
cada una de ellas. Estas asignaturas se evalúan de la siguiente manera:
 Matemáticas: Examen 90%, Promedio de tres tareas 10%.
 Física: Examen 80%, Promedio de dos tareas 20%.
 Química: Examen 85%, Promedio de tres tareas 15%.
"""
print("Matemáticas")
examen_matematicas = float(input("Ingrese la nota del examen (0-100): "))
tarea1_matematicas = float(input("Ingrese la nota de la tarea 1 (0-100): "))
tarea2_matematicas = float(input("Ingrese la nota de la tarea 2 (0-100): "))
tarea3_matematicas = float(input("Ingrese la nota de la tarea 3 (0-100): "))

print("\nFísica")
examen_fisica = float(input("Ingrese la nota del examen (0-100): "))
tarea1_fisica = float(input("Ingrese la nota de la tarea 1 (0-100): "))
tarea2_fisica = float(input("Ingrese la nota de la tarea 2 (0-100): "))

print("\nQuímica")
examen_quimica = float(input("Ingrese la nota del examen (0-100): "))
tarea1_quimica = float(input("Ingrese la nota de la tarea 1 (0-100): "))
tarea2_quimica = float(input("Ingrese la nota de la tarea 2 (0-100): "))
tarea3_quimica = float(input("Ingrese la nota de la tarea 3 (0-100): "))

promedio_tareas_matematicas = (tarea1_matematicas + tarea2_matematicas + tarea3_matematicas) / 3
promedio_matematicas = (examen_matematicas * 0.90) + (promedio_tareas_matematicas * 0.10)

promedio_tareas_fisica = (tarea1_fisica + tarea2_fisica) / 2
promedio_fisica = (examen_fisica * 0.80) + (promedio_tareas_fisica * 0.20)

promedio_tareas_quimica = (tarea1_quimica + tarea2_quimica + tarea3_quimica) / 3
promedio_quimica = (examen_quimica * 0.85) + (promedio_tareas_quimica * 0.15)

promedio_general = (promedio_matematicas + promedio_fisica + promedio_quimica) / 3

print("\nResultado")
print(f"Promedio en Matemáticas: {promedio_matematicas:.2f}")
print(f"Promedio en Física: {promedio_fisica:.2f}")
print(f"Promedio en Química: {promedio_quimica:.2f}")
print(f"Promedio general: {promedio_general:.2f}")