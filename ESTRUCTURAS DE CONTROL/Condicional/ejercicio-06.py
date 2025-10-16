"""
Enunciado: Lea el nombre, la edad, el sexo (1=femenino, 2=masculino) y el estado civil (1=soltero, 2=casado, 3=otro) de una persona e imprima el nombre y la edad de la persona sólo si esta es mujer menor de edad, de lo contrario indique qué estado civil tiene esa persona.
"""
nombre = input("Ingrese el nombre de la persona: ")
edad = int(input("Ingrese la edad: "))
sexo = int(input("Ingrese el sexo (1=femenino, 2=masculino): "))
estado_civil = int(input("Ingrese el estado civil (1=soltero, 2=casado, 3=otro): "))

estado_1 = "Soltero/a"
estado_2 = "Casado/a"
estado_3 = "Otro"

if sexo == 1 and edad < 18:
    print(f"Nombre: {nombre.title()}")
    print(f"Edad: {edad}")
else:
    if estado_civil == 1:
        print(estado_1)
    elif estado_civil == 2:
        print(estado_2)
    elif estado_civil == 3:
        print(estado_3)
    else:
        print(f"La persona tiene el estado civil: {estado_civil}")