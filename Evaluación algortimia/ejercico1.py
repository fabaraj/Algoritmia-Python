#•	Centro recreacional el ultimo respiro requiere determinar el pago que debe realizar una persona por el total de metros cúbicos que consume de agua al llenar una alberca 

altura=float(input("Ingrese la altura de la alberca: "))
longitud=float(input("Ingrese la longitud de la alberca: "))
profundidad=float(input("Ingrese la profundidad de la alberca: "))
precio_m3=float(input("Ingrese el costo por metro cubico de agua: "))

volumen=altura*longitud*profundidad
costo=volumen*precio_m3

print(f"El volumen de la alberca es de: {volumen:.2f} y el costo para llenarla es de: ${costo}")