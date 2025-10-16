"""
Enunciado: Leer el nombre de un empleado, el salario básico por hora y el número de horas trabajadas durante una semana. Calcular el salario neto, teniendo en cuenta que, si el número de horas trabajadas durante la semana es mayor a 48, esas horas de más se consideran horas extras y tienen un 25% de recargo.
"""
nombre = input("Ingrese el nombre del empleado: ")
salario_hora = float(input("Ingrese el salario básico por hora: "))
horas_trabajadas = float(input("Ingrese el número de horas trabajadas en la semana: "))

horas_normales = 48.0
salario_neto = 0.0

if horas_trabajadas <= horas_normales:
    salario_neto = salario_hora * horas_trabajadas
else:
    horas_extra = horas_trabajadas - horas_normales
    pago_normal = salario_hora * horas_normales
    pago_extra = horas_extra * salario_hora * 1.25
    salario_neto = pago_normal + pago_extra

print(salario_neto)