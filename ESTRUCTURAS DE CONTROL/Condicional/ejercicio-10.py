""""
Enunciado: Escribir un programa que lea la puntuación de un empleado (0.0, 0.4, 0.6 o más) y muestre su nivel de rendimiento y la cantidad de dinero que recibirá (2.400.000 multiplicado por la puntuación).
"""
puntuacion = float(input())
bonificacion = 2400000 * puntuacion

if puntuacion == 0.0:
    nivel = "Inaceptable"
elif puntuacion == 0.4:
    nivel = "Aceptable"
elif puntuacion >= 0.6:
    nivel = "Meritorio"
else:
    nivel = "Puntuación no reconocida"

print(nivel)
print(bonificacion)