import pandas as pd

SHEET_URL = "https://docs.google.com/spreadsheets/d/1W0L0JQmoc_5t-ElGoLSIXs6dJsXsxYGGWelpOs8WGtU/gviz/tq?tqx=out:csv&sheet=IMPORTACIONES"

df = pd.read_csv(SHEET_URL, dtype=str)

print("=== COLUMNAS DETECTADAS ===")
for i, col in enumerate(df.columns):
    print(f"[{i}] '{col}'")

print(f"\nTotal de filas leídas: {len(df)}")

print("\n=== ÚLTIMAS 10 FILAS CON NRO DAM ===")
col_dam = [c for c in df.columns if "DAM" in c.upper()][0]
df_con_dam = df[df[col_dam].notna() & (df[col_dam].str.strip() != "")]

print(df_con_dam.tail(10).to_string(index=False))

df.to_csv("volcado_completo.csv", index=False, encoding="utf-8-sig")
