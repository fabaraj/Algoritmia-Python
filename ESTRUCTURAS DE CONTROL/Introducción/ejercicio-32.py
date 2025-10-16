"""
32. Tres personas deciden invertir su dinero para fundar una empresa. Cada una de ellas
invierte una cantidad distinta. Obtener el porcentaje que cada uno invierte con respecto a
la cantidad total invertida.
"""
inversion1 = float(input("Ingrese la cantidad invertida por la persona 1: "))
inversion2 = float(input("Ingrese la cantidad invertida por la persona 2: "))
inversion3 = float(input("Ingrese la cantidad invertida por la persona 3: "))

total_inversion = inversion1 + inversion2 + inversion3
porcentaje1 = (inversion1 / total_inversion) * 100
porcentaje2 = (inversion2 / total_inversion) * 100
porcentaje3 = (inversion3 / total_inversion) * 100

print(f"\nPorcentaje de inversión de la persona 1: {porcentaje1:.2f}%")
print(f"Porcentaje de inversión de la persona 2: {porcentaje2:.2f}%")
print(f"Porcentaje de inversión de la persona 3: {porcentaje3:.2f}%")
