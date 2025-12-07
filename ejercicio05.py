import pandas as pd
import numpy as np

df = pd.read_csv('ventas.csv')
df.dropna(inplace=True)
df['Total'] = pd.to_numeric(df['Total'], errors='coerce').fillna(df['Total'].mean())

df['Total_con_descuento'] = df['Total'] - (df['Total'] * 0.10) 

TAX_RATE = 0.15

df['Impuesto'] = df['Total_con_descuento'] * TAX_RATE
df['Total_Final'] = df['Total_con_descuento'] + df['Impuesto']

percentiles = df['Total_Final'].quantile([0.33, 0.66]).values
bins = [df['Total_Final'].min() - 1, percentiles[0], percentiles[1], df['Total_Final'].max() + 1]
labels = ['Bajo', 'Medio', 'Alto']
df['Total_Final_Rango'] = pd.cut(df['Total_Final'], bins=bins, labels=labels, right=False)

print("Datos completos con Impuesto, Total_Final y Rango:")
print(df[['Total_Final', 'Impuesto', 'Total_Final_Rango']].to_string(index=False))
print("\nConteo de valores por 'Total_Final_Rango':")
print(df['Total_Final_Rango'].value_counts().to_string())