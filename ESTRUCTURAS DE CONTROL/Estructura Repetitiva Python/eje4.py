# EJERCICIO 4: Compañía de Seguros (Sueldo y Comisiones)

# Acumulador del total de comisiones pagadas por la empresa
total_comisiones_empresa = 0.0

# 1. Entrada del número de vendedores (N) (Asumimos entradas válidas)
n_vendedores = int(input("Ingrese el número de vendedores (N): "))

# 2. Entrada del sueldo base (Asumimos entradas válidas)
sueldo_base = float(input("Ingrese el sueldo base semanal para cada vendedor: "))

print("El porcentaje de comisión es del 10% sobre las ventas.")

# 3. Bucle FOR principal para cada vendedor
for i in range(1, n_vendedores + 1):
    print(f"\n--- Procesando Vendedor {i} de {n_vendedores} ---")
    
    suma_ventas_vendedor = 0.0
    
    # 4. Bucle FOR anidado para las 3 ventas semanales
    for j in range(1, 4):
        # Entrada de Venta (Asumimos entradas válidas)
        venta = float(input(f"  Ingrese el valor de la venta {j}: $"))
        
        suma_ventas_vendedor = suma_ventas_vendedor + venta
        
    # 5. Cálculos por vendedor
    COMISION_PORCENTAJE = 0.10
    comision_vendedor = suma_ventas_vendedor * COMISION_PORCENTAJE
    
    # Dinero total a recibir por el vendedor
    pago_total_vendedor = sueldo_base + comision_vendedor
    
    # 6. Acumular el total de comisiones para la empresa
    total_comisiones_empresa = total_comisiones_empresa + comision_vendedor
    
    # 7. Mostrar el pago total del vendedor
    print(f"\nResumen Vendedor {i}:")
    print(f"  Suma total de ventas: ${suma_ventas_vendedor:,.2f}")
    print(f"  Comisión recibida (10%): ${comision_vendedor:,.2f}")
    print(f"  Pago TOTAL a recibir (Sueldo Base + Comisión): ${pago_total_vendedor:,.2f}")

# 8. Mostrar el reporte de la empresa
print("\n" + "="*45)
print("             REPORTE DE LA EMPRESA")
print("="*45)
# Valor total de comisiones pagadas por la empresa
print(f"Valor total de comisiones pagadas por la empresa: ${total_comisiones_empresa:,.2f}")