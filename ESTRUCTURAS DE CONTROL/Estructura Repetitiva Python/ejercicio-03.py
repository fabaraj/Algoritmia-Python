"""
Una persona invierte su dinero en un banco que otorga un 2% de interés mensual. La ganancia de cada mes se reinvierte. El programa debe calcular y mostrar el capital acumulado al final de 12 meses.
"""
capital=float(input("Ingrese capital inicial: "))
interes=0.02

for mes in range(12):
    ganancia=capital*interes
    capital+=ganancia
    print("El capital acumulado al final de 12 meses es:", capital)

    #Ciclo While
    
# Pedimos el capital inicial
capital = float(input("Ingresa el capital inicial: "))

# Tasa de interés mensual (2%)
interes = 0.02

# Contador de meses
mes = 0

# Ciclo while: repetimos mientras no hayan pasado 12 meses
while mes < 12:
    # Calculamos la ganancia del mes y la reinvertimos
    capital = capital + (capital * interes)
    # O también: capital = capital * (1 + interes)
    
    # Aumentamos el contador de meses
    mes = mes + 1

# Mostramos el resultado final
print("El capital acumulado al final de 12 meses es:", capital)