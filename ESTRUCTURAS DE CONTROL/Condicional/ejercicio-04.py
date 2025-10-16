"""
Enunciado: Escribe un programa que pregunte la edad de una persona y determine si es elegible para obtener una licencia de conducir (a partir de los 18 años).
"""
edad_minima = 18
edad = int(input("Ingrese su edad: "))

if edad >= edad_minima:
    print(f"Tu edad es {edad} años.\nEres elegible para obtener una licencia de conducir.")
else:
    print(f"Aún no eres elegible. Debes ser mayor de edad.\nLa edad minima es de {edad_minima} años")