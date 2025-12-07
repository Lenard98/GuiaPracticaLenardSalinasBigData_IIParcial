import pandas as pd
import sys

df = pd.read_csv('ventas_procesadas.csv') 

search_text = input("Ingrese el nombre o parte del nombre del cliente: ")

if not search_text:
    print("No se ingresó ningún texto de búsqueda.")
    sys.exit()

df_busqueda = df[df['Cliente'].str.contains(search_text, case=False, na=False)]

total_encontrado = len(df_busqueda)
print(f"\nTotal de registros encontrados para '{search_text}': {total_encontrado}")

if total_encontrado > 0:
    print("\nResultado completo de la búsqueda:")
    print(df_busqueda[['Fecha', 'Cliente', 'Producto', 'Total_Final']].to_string(index=False))
else:
    print("No se encontraron coincidencias para la búsqueda.")