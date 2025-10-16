"""
Enunciado: Desarrollar un programa que determine si una persona es mayor de edad para ingresar a una función de cine, y en caso contrario, le informe que necesita la compañía de un adulto.
"""
edad_minima = 18
edad_persona = int(input("Ingrese tu edad para ingresar a la función de cine: "))

if edad_persona >= edad_minima:
    print("Puedes ingresar a la función de cine por ser mayor de edad")
else:
    print("Para ingresar a la función de cine debes ser mayor de edad")