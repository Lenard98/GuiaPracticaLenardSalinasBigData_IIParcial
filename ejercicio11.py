import pandas as pd

FILE_PATH = 'ventas.csv'
CHUNK_SIZE = 20

chunk_reader = pd.read_csv(FILE_PATH, chunksize=CHUNK_SIZE)
grupos_distribuidos = None

for i, chunk in enumerate(chunk_reader):
    chunk.dropna(inplace=True)
    chunk['Producto'] = chunk['Producto'].str.title()
    chunk['Total'] = pd.to_numeric(chunk['Total'], errors='coerce').fillna(0)
    chunk['Total_Final'] = (chunk['Total'] * 0.90) * 1.15 
    
    subtotal_producto_chunk = chunk.groupby('Producto')['Total_Final'].sum().reset_index().set_index('Producto')
    
    if grupos_distribuidos is None:
        grupos_distribuidos = subtotal_producto_chunk
    else:
        grupos_distribuidos = grupos_distribuidos.add(subtotal_producto_chunk, fill_value=0)

grupos_consolidados = grupos_distribuidos.reset_index()
grupos_consolidados.columns = ['Producto', 'Total_Final_Consolidado']
grupos_consolidados = grupos_consolidados.sort_values(by='Total_Final_Consolidado', ascending=False)

print("Resultado completo de la Agrupación Distribuida por Producto:")
print(grupos_consolidados.to_string(index=False))