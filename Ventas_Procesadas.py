import pandas as pd
import numpy as np
import os

print("---Proceso ETL: Creación del archivo 'ventas_procesadas.csv'---")

df = pd.read_csv('ventas.csv')

# Limpieza básica (nulos y duplicados)
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

# Validación y corrección de tipos
cols_to_convert = ['Cantidad', 'PrecioUnitario', 'Total']
for col in cols_to_convert:
    df[col] = pd.to_numeric(df[col], errors='coerce')
    df[col].fillna(df[col].mean(), inplace=True)

# Normalización de texto
df['Cliente'] = df['Cliente'].str.title()
df['Producto'] = df['Producto'].str.title()


# Campos dependientes (Descuento y Total_con_descuento)
DISCOUNT_RATE = 0.10
df['Descuento'] = df['Total'] * DISCOUNT_RATE
df['Total_con_descuento'] = df['Total'] - df['Descuento']

# Campos avanzados (Impuesto, Total_Final y Rangos)
TAX_RATE = 0.15
df['Impuesto'] = df['Total_con_descuento'] * TAX_RATE
df['Total_Final'] = df['Total_con_descuento'] + df['Impuesto']

# Clasificación de rangos
percentiles = df['Total_Final'].quantile([0.33, 0.66]).values
bins = [df['Total_Final'].min() - 1, percentiles[0], percentiles[1], df['Total_Final'].max() + 1]
labels = ['Bajo', 'Medio', 'Alto']
df['Total_Final_Rango'] = pd.cut(df['Total_Final'], bins=bins, labels=labels, right=False)


df.to_csv('ventas_procesadas.csv', index=False)
print("\n✅ Archivo 'ventas_procesadas.csv' creado exitosamente con todas las transformaciones (E1 a E5).")


print("\nContenido COMPLETO de 'ventas_procesadas.csv' (Todas las filas y columnas):\n")
print(df.to_string(index=False))