"""
13.	Dada una cantidad en pesos, obtener la equivalencia en dólares, asumiendo que la tasa de cambio es un dato que también debe ser ingresado por el usuario.
"""
pesos = float(input("Ingrese la cantidad en pesos: "))
tasa_cambio = float(input("Ingrese la tasa de cambio pesos por dolar: "))
tasa_cambio = pesos / tasa_cambio
print(f"La tasa de cambio de ${pesos} pesos es equivalente a ${tasa_cambio} dolares")