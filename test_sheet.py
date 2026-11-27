import pandas as pd

SHEET_URL = "https://docs.google.com/spreadsheets/d/1W0L0JQmoc_5t-ElGoLSIXs6dJsXsxYGGWelpOs8WGtU/export?format=csv&gid=0"

# 1. Leer la hoja completa como texto
df = pd.read_csv(SHEET_URL, dtype=str)
df.columns = df.columns.str.strip()

# 2. Seleccionar por posición exacta las columnas B, C, D, E, F, I (índices 1, 2, 3, 4, 5, 8)
df_clean = df.iloc[:, [1, 2, 3, 4, 5, 8]].copy()
df_clean.columns = ["ORDEN ADUANA", "NRO DAM", "ADUANA", "REGIMEN", "REFERENCIA", "OC"]

# 3. Limpiar espacios y filtrar filas que tengan al menos ORDEN ADUANA o NRO DAM
for col in df_clean.columns:
    df_clean[col] = df_clean[col].fillna("").str.strip()

df_clean = df_clean[(df_clean["ORDEN ADUANA"] != "") | (df_clean["NRO DAM"] != "")]

# 4. Guardar CSV limpio e imprimir vista previa en tabla
df_clean.to_csv("datos_limpios.csv", index=False, encoding="utf-8-sig")
print(df_clean.tail(25).to_string(index=False))
