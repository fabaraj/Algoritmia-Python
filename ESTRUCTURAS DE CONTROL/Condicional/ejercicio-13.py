"""
Ejercicio 13.
Categoría: Anidado
Enunciado: El consultorio del Dr. Lorenzo T. Mata Lozano cobra: las tres primeras citas a $50.000 c/u, las siguientes dos a $35.000 c/u, las tres siguientes a $20.000 c/u, y las restantes a $10.000 c/u. Se requiere determinar cuánto pagará el paciente por la cita y el monto total pagado por el tratamiento.
"""
cita_actual = int(input("Ingrese el número de cita (1, 2, 3, etc.): "))
print("Ingrese un número entero para la cita: ")

if cita_actual <= 0:
    print("El número de cita debe ser un entero positivo.")

costo_cita = 0
total_acumulado = 0

if cita_actual <= 3:
    costo_cita = 50000
    total_acumulado = cita_actual * costo_cita


elif cita_actual <= 5:
    costo_cita = 35000

    costo_fijo_base = 150000
 
    citas_en_nivel = cita_actual - 3
    costo_nivel = citas_en_nivel * costo_cita
    
    total_acumulado = costo_fijo_base + costo_nivel

elif cita_actual <= 8:
    costo_cita = 20000
    costo_fijo_base = 220000
  
    citas_en_nivel = cita_actual - 5
    costo_nivel = citas_en_nivel * costo_cita
    
    total_acumulado = costo_fijo_base + costo_nivel

else:
    costo_cita = 10000
    costo_fijo_base = 280000
    
    citas_en_nivel = cita_actual - 8
    costo_nivel = citas_en_nivel * costo_cita
    
    total_acumulado = costo_fijo_base + costo_nivel

print("\nRecibo de Tratamiento")
print(f"Número de cita: {cita_actual}")
print(f"Costo de la cita actual: ${costo_cita:,.0f}")
print(f"Monto total pagado por el tratamiento hasta la cita {cita_actual}: ${total_acumulado:,.0f}")