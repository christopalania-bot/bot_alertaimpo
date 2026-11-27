import pandas as pd

SHEET_URL = "https://docs.google.com/spreadsheets/d/1W0L0JQmoc_5t-ElGoLSIXs6dJsXsxYGGWelpOs8WGtU/export?format=csv&gid=0"

df = pd.read_csv(SHEET_URL, dtype=str)
df_clean = df.iloc[:, [1, 2, 3, 4, 5, 8]].copy()
df_clean.columns = ["ORDEN ADUANA", "NRO DAM", "ADUANA", "REGIMEN", "REFERENCIA", "OC"]

for col in df_clean.columns:
    df_clean[col] = df_clean[col].fillna("").str.strip()

df_clean = df_clean[(df_clean["ORDEN ADUANA"] != "") | (df_clean["NRO DAM"] != "")]
df_clean.to_csv("datos_limpios.csv", index=False, encoding="utf-8-sig")
print(df_clean.tail(20).to_string(index=False))
