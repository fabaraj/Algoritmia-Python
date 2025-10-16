"""
41. En un hospital existen tres áreas: Ginecología, Pediatría, Traumatología. El presupuesto
anual del hospital se reparte conforme a la siguiente tabla: Ginecología 40%,
Traumatología 30%, Pediatría 30%. Obtener la cantidad de dinero que recibirá cada área,
para cualquier monto presupuestal ingresado por el usuario.
"""
presupuesto_total = float(input("Ingrese el monto del presupuesto anual del hospital: "))
monto_ginecologia = presupuesto_total * 0.40
monto_traumatologia = presupuesto_total * 0.30
monto_pediatria = presupuesto_total * 0.30
print("El monto para Ginecología es:", monto_ginecologia)
print("El monto para Traumatología es:", monto_traumatologia)
print("El monto para Pediatría es:", monto_pediatria)