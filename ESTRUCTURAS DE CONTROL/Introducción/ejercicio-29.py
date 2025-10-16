"""
29. Calcular el nuevo salario de un obrero si obtuvo un incremento del 25% sobre su salario
anterior.
"""
salario_anterior = float(input("Ingrese el monto del salario antes devengado del obrero: "))
incremento = salario_anterior * 0.25
nuevo_salario = salario_anterior + incremento
print(f"El nuevo salario de un obrero con el incremento del 25% es de: ${nuevo_salario} pesos")