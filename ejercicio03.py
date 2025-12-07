import pandas as pd

df = pd.read_csv('ventas.csv') 
df.dropna(inplace=True)
df['Total'] = pd.to_numeric(df['Total'], errors='coerce').fillna(df['Total'].mean())

DISCOUNT_RATE = 0.10 # 10%

df['Descuento'] = df['Total'] * DISCOUNT_RATE

df['Total_con_descuento'] = df['Total'] - df['Descuento']


print("Datos completos con Descuento y Total_con_descuento:")
print(df[['Total', 'Descuento', 'Total_con_descuento']].to_string(index=False))