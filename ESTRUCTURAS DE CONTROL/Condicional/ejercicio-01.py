"""
Enunciado: Lea el nombre, la edad y el género (1=femenino, 2=masculino) de una persona y
si esta es de género masculino y mayor de edad imprima el nombre, de lo contrario imprima
el nombre y edad de la persona.
"""
nombre = input("Ingresa el nombre: ")
edad = int(input("Ingresa la edad: "))
genero = int(input("Ingresa el genero (1=femenino, 2=masculino): "))

if genero == 2 and edad >=18:
    print(f"El nombre de la persona es: {nombre.title()}")
else:
    print(f"Nombre: {nombre}.\nEdad: {edad} años.")