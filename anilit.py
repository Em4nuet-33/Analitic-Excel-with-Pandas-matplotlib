import openpyxl
import pandas as pd
import glob
from collections import Counter
import matplotlib.pyplot as plt


conteo_global = Counter()

for archivo in glob.glob("./Files/*.xlsx"):
    # Lee solo las columnas D y AF, desde la fila 20 hacia abajo
    df = pd.read_excel(
        archivo,
        skiprows=19,      # empieza en la fila 20
        usecols="D,AF"    # columnas Diagnóstico y Total
    )
    df.columns = ["Diagnostico", "Total"]
    df["Total"] = pd.to_numeric(df["Total"], errors="coerce")
    df = df.dropna(subset=["Total"])

    # Recorremos las filas
    for _, fila in df.iterrows():
        diag = fila["Diagnostico"]
        total = int(fila["Total"])  # aseguramos que sea entero
        conteo_global[diag] += total


# Top 10 diagnósticos
top10 = conteo_global.most_common(10)
top10_df = pd.DataFrame(top10, columns=["Diagnostico", "Total"])
top10_df.plot(kind="bar", x="Diagnostico", y="Total", legend=False)
plt.title("Top 10 Diagnósticos Anuales")
plt.ylabel("Casos Totales")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()
top10_df.to_excel("Top10_Diagnosticos.xlsx", index=False)
print("Top 10 exportado a 'Top10_Diagnosticos.xlsx'")