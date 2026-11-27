name: Prueba Importar Google Sheet

on:
  workflow_dispatch: # Te da un botón manual para ejecutarlo cuando quieras

permissions:
  contents: write    # Permite guardar volcado_completo.csv en el repo

jobs:
  probar-lectura:
    runs-on: ubuntu-latest
    steps:
      - name: Descargar repositorio
        uses: actions/checkout@v4

      - name: Configurar Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Instalar pandas
        run: pip install pandas

      - name: Ejecutar lectura del Sheet
        run: python test_sheet.py

      - name: Guardar CSV en el repositorio para inspección
        run: |
          git config user.name "github-actions"
          git config user.email "github-actions@github.com"
          git add volcado_completo.csv
          git commit -m "Prueba de volcado completo del Sheet" || exit 0
          git push
