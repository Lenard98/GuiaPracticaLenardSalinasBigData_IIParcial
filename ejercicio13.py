import pandas as pd

df = pd.read_csv('ventas_procesadas.csv') 

df_agrupado_multinivel = df.groupby(['Cliente', 'Producto'])['Total_Final'].sum().reset_index()
df_agrupado_multinivel = df_agrupado_multinivel.sort_values(by='Total_Final', ascending=False)

print("Resultado completo de la Agrupación Multinivel Cliente-Producto:")
print(df_agrupado_multinivel.to_string(index=False))