import pandas as pd

df = pd.read_csv('ventas.csv') 


print("Valores únicos de Cliente ANTES de la normalización:")
print(df['Cliente'].unique())


df['Cliente'] = df['Cliente'].str.title()
df['Producto'] = df['Producto'].str.title()


print("\nValores únicos de Cliente DESPUÉS de la normalización:")
print(df['Cliente'].unique())

print("\nValores únicos de Producto DESPUÉS de la normalización:")
print(df['Producto'].unique())