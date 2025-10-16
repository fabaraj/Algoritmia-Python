"""
31. Un vendedor recibe un sueldo base más un 10% extra por comisión de sus ventas. El
vendedor desea saber cuánto dinero obtendrá por concepto de comisiones por las tres
ventas que realiza en el mes y el total que recibirá en el mes, tomando en cuenta su
sueldo base y comisiones. Las tres ventas deben ser ingresadas por el usuario.
"""
sueldo_base = float(input("Ingrese el sueldo base del vendedor: "))
venta1 = float(input("Ingrese el monto de la primera venta: "))
venta2 = float(input("Ingrese el monto de la segunda venta: "))
venta3 = float(input("Ingrese el monto de la tercera venta: "))

total_ventas = venta1 + venta2 + venta3
comisiones = total_ventas * 0.10  # 10% de las ventas
sueldo_total = sueldo_base + comisiones

print(f"\nTotal por concepto de comisiones: ${comisiones:.2f}")
print(f"Total a recibir en el mes: ${sueldo_total:.2f}")