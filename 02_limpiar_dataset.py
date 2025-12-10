# Script para limpiar el dataset de ventas
import pandas as pd
import numpy as np
import os

print("🔄 Iniciando limpieza del dataset...")

# Cargar dataset raw
df = pd.read_csv("data/raw/business_sales_raw.csv")
print(f"\n📊 Dataset original: {df.shape[0]} filas x {df.shape[1]} columnas")

# 1. Revisión de valores nulos
print("\n📋 Valores nulos por columna:")
print(df.isnull().sum())

# 2. Revisar duplicados
duplicados = df.duplicated().sum()
print(f"\n🔍 Registros duplicados: {duplicados}")

# 3. Limpieza de valores nulos
# name y description tienen muy pocos nulos (1-2 registros), los eliminamos
df_clean = df.dropna(subset=['name', 'description'])
print(f"\n✅ Eliminados {df.shape[0] - df_clean.shape[0]} registros con valores nulos")

# 4. Eliminar duplicados si existen
if duplicados > 0:
    df_clean = df_clean.drop_duplicates()
    print(f"✅ Eliminados {duplicados} registros duplicados")

# 5. Validación de tipos de datos
print("\n📝 Tipos de datos:")
print(df_clean.dtypes)

# 6. Limpieza de la columna URL (no es necesaria para el análisis)
df_clean = df_clean.drop(columns=['url'], errors='ignore')

# 7. Convertir columnas categóricas
categorical_columns = ['Product Position', 'Promotion', 'Product Category', 'Seasonal', 
                       'brand', 'currency', 'terms', 'section', 'season', 'material', 'origin']
for col in categorical_columns:
    if col in df_clean.columns:
        df_clean[col] = df_clean[col].astype('category')

print("\n✅ Columnas categóricas convertidas")

# 8. Validar rangos de valores numéricos
print("\n📈 Rangos de valores numéricos:")
print(f"  - Sales Volume: {df_clean['Sales Volume'].min()} - {df_clean['Sales Volume'].max()}")
print(f"  - Price: {df_clean['price'].min()} - {df_clean['price'].max()}")

# 9. Crear columnas adicionales útiles para el análisis
# Categoría de precio
df_clean['price_category'] = pd.cut(df_clean['price'], 
                                     bins=[0, 20, 40, 60, float('inf')],
                                     labels=['Bajo', 'Medio', 'Alto', 'Premium'])

# Categoría de volumen de ventas
df_clean['sales_category'] = pd.cut(df_clean['Sales Volume'],
                                      bins=[0, 750, 1000, 1250, float('inf')],
                                      labels=['Bajo', 'Medio', 'Alto', 'Muy Alto'])

# Revenue estimado (precio * volumen de ventas)
df_clean['revenue'] = df_clean['price'] * df_clean['Sales Volume']

print("\n✅ Columnas derivadas creadas: price_category, sales_category, revenue")

# 10. Guardar dataset limpio
output_path = "data/processed/business_sales_clean.csv"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
df_clean.to_csv(output_path, index=False)

print(f"\n💾 Dataset limpio guardado en: {output_path}")
print(f"📊 Dataset final: {df_clean.shape[0]} filas x {df_clean.shape[1]} columnas")

# Resumen final
print("\n" + "="*60)
print("📊 RESUMEN DE LIMPIEZA")
print("="*60)
print(f"Registros originales: {df.shape[0]}")
print(f"Registros finales: {df_clean.shape[0]}")
print(f"Registros eliminados: {df.shape[0] - df_clean.shape[0]}")
print(f"Columnas originales: {df.shape[1]}")
print(f"Columnas finales: {df_clean.shape[1]}")
print("="*60)

print("\n✅ Limpieza completada exitosamente!")
