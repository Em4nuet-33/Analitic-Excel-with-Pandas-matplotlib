import pandas as pd
from collections import Counter

conteo_global = Counter()

archivo = "./consultas/consulta_prueba.xls"

# Lee todas las hojas del archivo
hojas = pd.read_excel(archivo, sheet_name=None, usecols="X")

# Ajusta las filas según el índice de pandas (ejemplo: Excel fila 13,17,21,25,29 → índices [12,16,20,24,28])
filas_objetivo = [12,16,20,24,28]

for nombre, df in hojas.items():
    # Selecciona las filas que te interesan
    df = df.iloc[filas_objetivo]

    # Renombrar columna
    df.columns = ["Tipo_consulta"]

    # Convertir texto "0"/"1" a número
    df["Tipo_consulta"] = df["Tipo_consulta"].astype(str).str.strip()
    df["Tipo_consulta"] = pd.to_numeric(df["Tipo_consulta"], errors="coerce")

    # Contar 0 y 1
    for valor in df["Tipo_consulta"].dropna():
        if valor in [0, 1]:
            conteo_global[int(valor)] += 1

# Mostrar resultado global
print("Conteo total en todas las hojas:")
for tipo, total in conteo_global.items():
    print(f"Tipo {tipo}: {total}")

# Exportar a Excel
conteo_df = pd.DataFrame(conteo_global.items(), columns=["Tipo_consulta", "Total"])
print("conteo::::", conteo_df)
conteo_df.to_excel("Conteo_consultas_todas_hojas.xlsx", index=False)
print("Conteo exportado a 'Conteo_consultas_todas_hojas.xlsx'")
