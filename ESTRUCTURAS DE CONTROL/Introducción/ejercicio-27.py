"""
27. Una panadería vende barras de pan a 3.49€ cada una. El pan que no es del día tiene un
descuento del 60%. Escribir un programa que comience leyendo el número de barras
vendidas que no son del día. Después, el programa debe mostrar el precio habitual de una
barra de pan, el descuento que se le hace por no ser fresca y el coste final total.
"""
precio_barra_pan = 3.49
descuento = 0.60

barras_vendidas_no_frescas = int(input("Ingresar el número de barras de pan no frescas vendidas: "))

descuento_por_barra = precio_barra_pan * descuento
precio_final_por_barra = precio_barra_pan - descuento_por_barra

costo_total = precio_final_por_barra * barras_vendidas_no_frescas

print(f"Precio habitual de una barra de pan: {precio_barra_pan:.2f}€")
print(f"Descuento aplicado por barra: {descuento_por_barra:.2f}€")
print(f"Coste final total de la venta: {costo_total:.2f}€")