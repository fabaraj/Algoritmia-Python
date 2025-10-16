acumulador=0
for i in range(1,13):
    capital_ahorro=float(input(f"Ingresar monto a ahorrar del mes {i}: $"))
    acumulador+=capital_ahorro
print(f"El total ahorrado en el año es de: ${acumulador:.2f}")