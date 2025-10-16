n=int(input("Ingrese numero de alumnos: "))
suma=0
contador=0
while contador < n:
    calificacion=float(input(f"Ingrese calificacion: {contador+1}: "))
    suma+=calificacion
    contador+=1
    promedio=suma/n
print("El promedio de calificación es:", promedio)