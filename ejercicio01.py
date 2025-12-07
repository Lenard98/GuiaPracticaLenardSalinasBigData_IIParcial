import pandas as pd


df = pd.read_csv('ventas.csv')
initial_count = len(df)

print(f"Registros iniciales: {initial_count}")

null_counts = df.isnull().sum()
print("\nValores nulos por columna (antes de la limpieza):")
print(null_counts[null_counts > 0])

df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

final_count = len(df)
print(f"\nTotal final de registros (después de limpieza): {final_count}")