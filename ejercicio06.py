import pandas as pd

df = pd.read_csv('ventas_procesadas.csv') 

threshold = df['Total_Final'].quantile(0.75)

df_filtrado = df[df['Total_Final'] > threshold]
df_ordenado = df_filtrado.sort_values(by='Total_Final', ascending=False)

print(f"Umbral de Total_Final para filtrar: {threshold:.2f}")
print(f"Total de registros filtrados: {len(df_ordenado)}")
print("\nResultado completo de los registros filtrados y ordenados:")
print(df_ordenado[['Fecha', 'Cliente', 'Producto', 'Total_Final']].to_string(index=False))