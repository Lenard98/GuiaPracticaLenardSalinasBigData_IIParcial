import pandas as pd

FILE_PATH = 'ventas.csv'
CHUNK_SIZE = 20

chunk_reader = pd.read_csv(FILE_PATH, chunksize=CHUNK_SIZE)
total_global = 0.0

for i, chunk in enumerate(chunk_reader):
    chunk['Total'] = pd.to_numeric(chunk['Total'], errors='coerce').fillna(0)
    subtotal_chunk = chunk['Total'].sum()
    total_global += subtotal_chunk
    print(f"Chunk {i+1} Subtotal: {subtotal_chunk:.2f}. Total acumulado: {total_global:.2f}")

print(f"\nTotal Acumulado (Cálculo Distribuido): {total_global:.2f}")