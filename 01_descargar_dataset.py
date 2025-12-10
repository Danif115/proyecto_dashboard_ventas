# Script para descargar el dataset de ventas desde Kaggle
# Dataset: Business Sales Data
import kagglehub
import pandas as pd
import os
from pathlib import Path

print("🔄 Descargando dataset desde Kaggle...")

# Descargar el dataset completo
path = kagglehub.dataset_download("ayeshaseherr/buisness-sales")

print(f"📂 Dataset descargado en: {path}")

# Buscar el archivo CSV en la carpeta descargada
csv_files = list(Path(path).glob("*.csv"))
print(f"\n📄 Archivos encontrados: {[f.name for f in csv_files]}")

# Cargar el primer archivo CSV encontrado
if csv_files:
    # El archivo usa punto y coma (;) como separador
    df = pd.read_csv(csv_files[0], sep=';')
    print(f"\n✅ Cargando archivo: {csv_files[0].name}")
else:
    raise FileNotFoundError("No se encontró ningún archivo CSV en el dataset descargado")

print("\n✅ Dataset descargado exitosamente!")
print(f"\n📊 Dimensiones del dataset: {df.shape[0]} filas x {df.shape[1]} columnas")
print("\n📋 Primeros 5 registros:")
print(df.head())

print("\n📝 Información del dataset:")
print(df.info())

print("\n📈 Estadísticas descriptivas:")
print(df.describe())

# Guardar el dataset en formato CSV para uso posterior
output_path = "data/raw/business_sales_raw.csv"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
df.to_csv(output_path, index=False)
print(f"\n💾 Dataset guardado en: {output_path}")
