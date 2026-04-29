## 📊 Excel Data Analyzer & Normalizer
Este repositorio contiene un conjunto de herramientas en Python diseñadas para la automatización, normalización y análisis estadístico de grandes volúmenes de datos provenientes de archivos Excel (.xlsx).

---

## 🚀 Scripts Incluidos

1. *normalizacion.py*
Se encarga de estandarizar los nombres y estructuras de los archivos dentro de la carpeta /Files. Ideal para preparar datos antes de un procesamiento masivo cuando los archivos vienen con formatos inconsistentes.

2. *anilit.py*
Script de análisis avanzado que utiliza Pandas y Faster-Whisper (si integras audio) para:

- Extraer datos específicos (Columnas D y AF) ignorando encabezados innecesarios (skiprows).

- Realizar conteos globales acumulativos.

- Generar visualizaciones gráficas con Matplotlib.

- Exportar resultados procesados a un nuevo archivo Excel (Top10_Diagnosticos.xlsx).
3. *conteoconsulta.py*
- Especializado en el procesamiento de reportes multi-hoja:

- Lectura Integral: Escanea todas las hojas de un archivo .xls de una sola vez.

- Extracción de Precisión: Utiliza iloc para extraer datos de filas exactas (índices 12, 16, 20, 24, 28) donde se encuentran los indicadores clave.

- Cuantificación de Tipos: Clasifica y cuenta ocurrencias de valores binarios (0 y 1) a través de todo el libro de Excel.

- Reporte Consolidado: Genera un archivo Conteo_consultas_todas_hojas.xlsx con la sumatoria total de cada tipo de consulta.

---

## 🛠️ Instalación y Uso
- Clonar el repositorio

- Instalar dependencias:

```bash
pip install pandas openpyxl matplotlib xlrd
```
---
- Ejemplo de ejecución de análisis:

```bash
python anilit.py
```
