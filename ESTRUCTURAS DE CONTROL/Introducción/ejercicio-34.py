"""
34. Un estudiante desea saber cuál será su calificación final en la asignatura de Algoritmos.
Dicha calificación se compone de los siguientes porcentajes: 55% del promedio de sus tres
calificaciones parciales, 30% de la calificación del examen final y 15% de la calificación de
un trabajo final.
"""
calificacion_1 = float(input("Ingrese la calificación del primer parcial: "))
calificacion_2 = float(input("Ingrese la calificación del segundo parcial: "))
calificacion_3 = float(input("Ingrese la calificación del tercer parcial: "))
examen_final = float(input("Ingrese la calificación del examen final: "))
trabajo_final = float(input("Ingrese la calificación del trabajo final: "))

promedio_parciales = (calificacion_1 + calificacion_2 + calificacion_3) / 3

calificacion_final = (promedio_parciales * 0.55) + (examen_final * 0.30) + (trabajo_final * 0.15)

print(f"\nLa calificación final en Algoritmos es: {calificacion_final:.2f}")