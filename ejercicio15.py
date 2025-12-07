import pandas as pd
import os

df = pd.read_csv('ventas_procesadas.csv') 

df_resumen_cliente_producto = df.groupby(['Cliente', 'Producto'])['Total_Final'].sum().reset_index()
df_resumen_cliente_producto.to_csv('resumen_cliente_producto.csv', index=False)
print("1. Archivo 'resumen_cliente_producto.csv' (Resumen 1) exportado.")

df_resumen_producto = df.groupby('Producto')['Total_Final'].sum().reset_index()
df_resumen_producto.to_csv('resumen_producto.csv', index=False)
print("2. Archivo 'resumen_producto.csv' (Resumen 2) exportado.")

PARTITION_DIR = '.' 
productos_unicos = df['Producto'].unique()
contador_archivos = 0

print("\nIniciando exportación individual de archivos por Producto...")

for producto in productos_unicos:
    
    filename_safe = producto.replace(' ', '_').replace('/', '-').replace('\\', '-').replace(':', '_')
    filename_safe = filename_safe.replace('"', '').replace('*', '').replace('?', '').replace('<', '').replace('>', '').replace('|', '')
    
    df_particion = df[df['Producto'] == producto]
    file_path = os.path.join(PARTITION_DIR, f'{filename_safe}.csv')
    df_particion.to_csv(file_path, index=False)
    contador_archivos += 1

print(f"3. Total de {contador_archivos} archivos individuales por producto exportados en el directorio actual.")
print("\n--- RESUMEN DE DATOS GENERADOS ---")

print("Contenido del Resumen por Cliente y Producto (Muestra de Agrupación):")
print(df_resumen_cliente_producto.head(10).to_string(index=False))