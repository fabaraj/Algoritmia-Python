num_clientes = int(input("Ingresar cantidad de clientes: "))

total_global = 0  # Acumulador del total recaudado en el día

for cliente in range(num_clientes):
    print(f"\n--- Cliente {cliente + 1} ---")
    
    # Pedimos cuántos artículos compró este cliente
    num_articulos = int(input("Ingresar cantidad de articulos comprados: "))
    
    total_cliente = 0  # Acumulador del total de este cliente
    
    # Ciclo para cada artículo del cliente
    for articulo in range(num_articulos):
        precio = float(input(f"Ingrese el precio del artículo {articulo + 1}: "))
        total_cliente += precio  # Sumamos el precio al total del cliente
    
    # Mostramos el total a pagar por este cliente
    print(f"Total a pagar por cliente {cliente + 1}: ${total_cliente:.2f}")
    
    # Sumamos el total del cliente al total global
    total_global += total_cliente

# Mostramos el total recaudado al final del día
print(f"\nTotal recaudado al final del día: ${total_global:.2f}")