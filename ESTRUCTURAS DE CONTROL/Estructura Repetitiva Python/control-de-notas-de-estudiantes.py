"""
Crear un algoritmo que permita registrar varios estudiantes.
El programa debe:
1. Pedir el nombre del estudiante y la cantidad de notas que posee.
2. Leer cada una de sus notas (valores entre 0 y 10).
3. Calcular el promedio de esas notas.
4. Indicar su desempeño segun promedio:
   - 'Desempeño excelente' si el promedio es 10.
   - 'Aprobado' si el promedio es mayor a 7.
   - 'Reprobado' si el promedio es 7 o menos.
5. El registro debe repetirse mientras el usuario desee agregar mas estudiantes.
6. Al finalizar, mostrar el promedio general del grupo (promedio de todos los promedios individuales).
"""
# Definición de variables iniciales para el cálculo del promedio general
suma_promedios = 0
contador_estudiantes = 0

while True:
    print(f"REGISTRO DE ESTUDIANTE N°{contador_estudiantes + 1}")
    
    # 1. Pedir el nombre del estudiante
    nombre = input("Ingrese el nombre del estudiante: ")
    
    # 1. Pedir la cantidad de notas (con validación básica)
    while True:
            cant_notas = int(input("Ingrese la cantidad de notas: "))
            if cant_notas >= 0:
                break
            else:
                print("Entrada inválida. Ingrese un número entero.")
            
    suma_notas = 0.0
    
    # 2. Ciclo FOR:
    if cant_notas > 0:
        print("\nIngreso de notas")
        for i in range(cant_notas):
            while True:
                    # 2. Leer cada una de sus notas (validación entre 0 y 10)
                    nota = float(input(f"Ingrese la nota {i + 1} (entre 0 y 10): "))
                    if 0 <= nota <= 10:
                        suma_notas += nota
                        break
                    else:
                        print("Error: La nota debe ser entre 0 y 10. Intente de nuevo.")
    
    # 3. Calcular promedio individual
    if cant_notas > 0:
        promedio = suma_notas / cant_notas
        print(f"\nEl promedio de {nombre} es: {promedio:.2f}")
    else:
        promedio = 0.0
        print(f"\nEl estudiante {nombre} no tiene notas registradas. Promedio: 0.00")
        
    # 4. Evaluar desempeño con condicionales
    # 'Segun' se traduce a 'if/elif/else' en Python
    desempeno = ""
    if promedio == 10.0:
        desempeno = "¡Desempeño excelente!"
    elif promedio > 7.0:
        desempeno = "Aprobado"
    else: # promedio <= 7.0
        desempeno = "Reprobado"
        
    print(f"Desempeño: {desempeno}")
    
    # Acumular datos para el promedio general
    suma_promedios += promedio
    contador_estudiantes += 1
    
    # 5. Preguntar si desea continuar (Control del bucle 'while')
    continuar = input("¿Desea registrar otro estudiante? (S/N): ").strip().upper()
    
    if continuar == "N":
        break # Sale del bucle 'while True'

# 6. Mostrar promedio general del grupo
if contador_estudiantes > 0:
    promedio_general = suma_promedios / contador_estudiantes
    print(f"Total de estudiantes registrados: {contador_estudiantes}")
    print(f"EL PROMEDIO GENERAL DEL GRUPO ES: {promedio_general:.2f}")
else:
    print("Registro finalizado. No se registraron estudiantes.")