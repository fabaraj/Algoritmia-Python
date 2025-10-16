edad = 18
if edad >=18:
    print(f"Tu edad es: {edad} años")
    print("Eres mayor de edad: Puedes votar.")

#Ejemplo 2
edad = int(input("Introduce tu edad: "))
if edad >=18:
    print("Eres mayor de edad: Puedes votar.")
else:
    print("Eres menor de edad: No puedes votar.")


#Ejemplo 3
nota = int(input("Introduce tu nota: "))
if nota >= 9:
    print("Excelente. Has aprobado la asignatura.")
elif nota >= 7:
    print("Sobresaliente")
elif nota >= 5:
    print("Aprobado")
elif nota == 3:
    print("Suspenso")
else:
    print("Recuperar")