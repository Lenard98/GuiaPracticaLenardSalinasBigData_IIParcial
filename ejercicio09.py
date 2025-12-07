import pandas as pd

FILE_PATH = 'ventas.csv'
CHUNK_SIZE = 20

chunk_reader = pd.read_csv(FILE_PATH, chunksize=CHUNK_SIZE)

total_registros_procesados = 0
num_chunks = 0

for i, chunk in enumerate(chunk_reader):
    total_registros_procesados += len(chunk)
    num_chunks += 1
    print(f"Chunk {i+1} procesado: {len(chunk)} registros")

print(f"\nTotal de chunks procesados: {num_chunks}")
print(f"Total de registros procesados: {total_registros_procesados}")