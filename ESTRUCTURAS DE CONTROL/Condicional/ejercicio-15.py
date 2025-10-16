"""
Enunciado: El Ministerio de Trabajo requiere clasificar a las personas que se jubilarán en el año 2030. Existen tres tipos: por edad (60+ años y <25 años de antigüedad), por antigüedad joven (<60 años y 25+ años de antigüedad), por antigüedad adulta (60+ años y 25+ años de antigüedad).
"""
edad = int(input("Ingrese la edad de la persona (años): "))
antiguedad = int(input("Ingrese los años de antigüedad laboral: "))
print("Error: Ingrese números enteros válidos.")

if edad <= 0 or antiguedad < 0:
    print("Error: La edad debe ser positiva y la antigüedad no puede ser negativa.")

print("\nResultado de la Clasificación")

if edad >= 60 and antiguedad >= 25:
    print("Clasificación: Por Antigüedad Adulta")
    print("La persona cumple con la edad (60+) y la antigüedad (25+) requeridas.")
    
elif antiguedad >= 25:
    print("Clasificación: Por Antigüedad Joven")
    print("La persona tiene alta antigüedad (25+) pero es menor de 60 años.")
    
elif edad >= 60:
    print("Clasificación: Por Edad")
    print("La persona tiene la edad requerida (60+) pero baja antigüedad (<25 años).")

else:
    print("Clasificación: No Aplica")
    print("La persona no cumple con los criterios mínimos de edad (60) ni de antigüedad (25) para ser clasificada.")