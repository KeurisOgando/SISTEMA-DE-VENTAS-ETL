import pandas as pd

print("=" * 50)
print("SISTEMA ETL - PROCESAMIENTO DE DATOS")
print("=" * 50)

# 1. Leer datos
print("\n1. LEYENDO DATOS...")

clientes = pd.DataFrame([
    [1, 'Juan Perez', 'juan@mail.com', 'Madrid', 'España'],
    [2, 'Maria Lopez', 'maria@mail.com', 'Barcelona', 'España']
], columns=['id_cliente', 'nombre', 'email', 'ciudad', 'pais'])

productos = pd.DataFrame([
    [101, 'Laptop', 'Electronica', 850.50, 10],
    [102, 'Mouse', 'Electronica', 25.99, 50]
], columns=['id_producto', 'nombre', 'categoria', 'precio', 'stock'])

ventas = pd.DataFrame([
    [1001, 1, 101, '2024-01-15', 1, 850.50],
    [1002, 1, 102, '2024-01-15', 2, 25.99]
], columns=['id_venta', 'id_cliente', 'id_producto', 'fecha', 'cantidad', 'precio'])

print(f"Clientes: {len(clientes)}")
print(f"Productos: {len(productos)}")
print(f"Ventas: {len(ventas)}")

# 2. Procesar datos
print("\n2. PROCESANDO DATOS...")

ventas['subtotal'] = ventas['cantidad'] * ventas['precio']

print("Datos procesados")
print(f"Total ventas: ${ventas['subtotal'].sum():.2f}")

# 3. Mostrar resultados
print("\n3. RESULTADOS:")
print("\nClientes:")
print(clientes)
print("\nProductos:")
print(productos)
print("\nVentas con subtotal:")
print(ventas)

print("\n" + "=" * 50)
print("PROCESO TERMINADO")
print("=" * 50)