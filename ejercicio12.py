import pandas as pd

FILE_PATH = 'ventas.csv'
CHUNK_SIZE = 64

chunk_reader = pd.read_csv(FILE_PATH, chunksize=CHUNK_SIZE)
lista_chunks = [chunk for chunk in chunk_reader]

df_unificado = pd.concat(lista_chunks, ignore_index=True)

print(f"Total de registros del DataFrame resultante: {len(df_unificado)}")
print("\nResultado completo del DataFrame unificado:")
print(df_unificado.to_string(index=False))