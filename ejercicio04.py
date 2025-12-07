import pandas as pd
df = pd.read_csv('ventas.csv') 
cols_to_convert = ['Cantidad', 'PrecioUnitario', 'Total']
for col in cols_to_convert:
    df[col] = pd.to_numeric(df[col], errors='coerce')
    df[col].fillna(df[col].mean(), inplace=True)

print("Tipos de datos después de la corrección:")
df[cols_to_convert].info()
print("\nDatos completos de las columnas corregidas:")
print(df[cols_to_convert].to_string(index=False))