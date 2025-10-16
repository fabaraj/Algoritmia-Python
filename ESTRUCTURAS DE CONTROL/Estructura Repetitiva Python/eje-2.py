# EJERCICIO 2: Expendio de Naranjas (15 Clientes)

# Constante de precio (asumido)
PRECIO_KILO = 2500.0

# Acumulador del total para la tienda
total_tienda = 0.0

# Bucle FOR para procesar a los 15 clientes
for i in range(1, 16):
    print(f"\n--- Cliente {i} de 15 ---")
    
    # 1. Registrar la cantidad de kilos (Asumimos entradas válidas)
    kilos_cliente = float(input("Ingrese cantidad de kilos comprados: "))

    # Inicializar cálculos
    subtotal = kilos_cliente * PRECIO_KILO
    descuento = 0.0
    
    # 2. Aplicar descuento del 15% si compra más de 10 kilos (Condicional)
    if kilos_cliente > 10:
        descuento = subtotal * 0.15
        
    # Calcular cuánto paga el cliente
    total_pagar = subtotal - descuento
    
    # Acumular el total que recibirá la tienda
    total_tienda = total_tienda + total_pagar
    
    # Mostrar cuánto paga cada cliente
    print(f"Subtotal de la compra: ${subtotal:,.2f}")
    print(f"Descuento aplicado: ${descuento:,.2f}")
    print(f"Total a pagar por el cliente {i}: ${total_pagar:,.2f}")

# 3. Mostrar el total global
print("\n" + "="*40)
print("             REPORTE FINAL")
print("="*40)
print(f"Total global recaudado por la tienda: ${total_tienda:,.2f}")