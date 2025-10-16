nombre_usuario = input("Ingresa tu nombre: ")
apellido_usuario = input("Ingresa tu apellido: ")
edad_usuario = int(input("Ingresa tu edad: "))

print(f"Te llamas {nombre_usuario.title()} {apellido_usuario.title()} y tienes {edad_usuario} años")
# CONDICIONAL SIMPLE
if edad_usuario >=18:
    print("Ya no tienes que pedirle permiso a tus padres de ir a party")
else:
    print("Tienes que obedecer a tus padres")