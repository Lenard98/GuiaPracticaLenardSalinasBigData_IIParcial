import pandas as pd
import time
import numpy as np

FILE_PATH = 'ventas.csv'
CHUNK_SIZE = 20



#  Método 1: Lectura Normal
start_time_normal = time.time()
df_normal = pd.read_csv(FILE_PATH)
df_normal.dropna(inplace=True)
df_normal['Total'] = pd.to_numeric(df_normal['Total'], errors='coerce').fillna(df_normal['Total'].mean())
df_normal['Total_Final'] = (df_normal['Total'] * 0.90) * 1.15 
df_agrupado_normal = df_normal.groupby('Producto')['Total_Final'].sum()
end_time_normal = time.time()
time_normal = end_time_normal - start_time_normal


#  Método 2: Lectura por Chunks 
start_time_chunks = time.time()
chunk_reader_bench = pd.read_csv(FILE_PATH, chunksize=CHUNK_SIZE)
grupos_distribuidos_bench = None

for chunk in chunk_reader_bench:
    chunk.dropna(inplace=True)
    chunk['Total'] = pd.to_numeric(chunk['Total'], errors='coerce').fillna(0)
    chunk['Total_Final'] = (chunk['Total'] * 0.90) * 1.15 
    
    subtotal_producto_chunk = chunk.groupby('Producto')['Total_Final'].sum().reset_index().set_index('Producto')
    if grupos_distribuidos_bench is None:
        grupos_distribuidos_bench = subtotal_producto_chunk
    else:
        grupos_distribuidos_bench = grupos_distribuidos_bench.add(subtotal_producto_chunk, fill_value=0)
        
grupos_consolidados_bench = grupos_distribuidos_bench.sum(axis=1) 
end_time_chunks = time.time()
time_chunks = end_time_chunks - start_time_chunks

print(f"\nTiempo de procesamiento (Método Normal/Pandas): {time_normal:.4f} segundos")
print(f"Tiempo de procesamiento (Lectura por Chunks/Simulación Distribuida): {time_chunks:.4f} segundos")