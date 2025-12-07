import pandas as pd
import sys



df = pd.read_csv('ventas_procesadas.csv') 

try:
    min_total = float(input("Ingrese el Total MÍNIMO (ejemplo: 2000): "))
    max_total = float(input("Ingrese el Total MÁXIMO (ejemplo: 5000): "))
except ValueError:
    print("Error: El total debe ser un número válido.")
    sys.exit()

producto_raw = input("Ingrese el nombre exacto del PRODUCTO (ejemplo:Teclado Mecánico): ")
producto_esp = producto_raw.strip().title()

clientes_input = input("Ingrese la lista de Clientes(ejemplo: Carlos Pérez, Luis Hernández, Lucía Torres): ")
clientes_set = [c.strip().title() for c in clientes_input.split(',')]


cond_total = (df['Total_Final'] >= min_total) & (df['Total_Final'] <= max_total)
cond_producto = df['Producto'] == producto_esp
cond_clientes = df['Cliente'].isin(clientes_set)

df_filtrado_multiple = df[cond_total & cond_producto & cond_clientes]

total_registros = len(df_filtrado_multiple)
print(f"\nTotal de registros encontrados: {total_registros}")

if total_registros > 0:
    print("\nResultado completo del filtrado múltiple:")
    print(df_filtrado_multiple[['Fecha', 'Cliente', 'Producto', 'Total_Final']].to_string(index=False))
else:
    print("No se encontraron coincidencias para los criterios especificados.")