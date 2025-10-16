"""
30. Se requiere determinar el sueldo semanal de un trabajador con base en las horas que
trabaja y el pago por hora que recibe.
"""
horas_trabajadas =  int(input("Ingrese las horas trabajadas del trabajador: "))
pago_por_hora = int(input("Ingrese el pago por hora: "))
pago_semanal = horas_trabajadas*pago_por_hora

print(f"El sueldo semanal del trabajador con base a las {horas_trabajadas} horas trabajadas y el pago por hora que recibe es de ${pago_por_hora} pesos colombianos. \n El sueldo semanal es de ${pago_semanal} pesos colombianos.")