# 📊 Proyecto Dashboard de Análisis de Ventas

## 🎯 Objetivo del Proyecto
Análisis exhaustivo de datos de ventas de negocio mediante la descarga, limpieza y visualización interactiva de un dataset de Kaggle.

## 📦 Dataset
- **Fuente**: Kaggle - [Business Sales Dataset](https://www.kaggle.com/datasets/ayeshaseherr/buisness-sales)
- **Registros**: 20,250 productos (después de limpieza)
- **Columnas**: 19 variables (17 originales + 2 derivadas)

## 🚀 Ejecución del Proyecto

### 1. Descargar el Dataset
```bash
python 01_descargar_dataset.py
```
Este script descarga el dataset desde Kaggle y lo guarda en `data/raw/`

### 2. Limpiar el Dataset
```bash
python 02_limpiar_dataset.py
```
Realiza limpieza de datos y crea variables derivadas, guardando el resultado en `data/processed/`

### 3. Ejecutar el Dashboard
```bash
streamlit run 03_dashboard.py
```
Abre un dashboard interactivo en tu navegador

## 🎛️ Controles Interactivos del Dashboard

El dashboard incluye **3 controles diferentes** para análisis personalizado:

### Control 1: 🏷️ Selección de Marca (Multiselect)
- Permite seleccionar una o múltiples marcas
- Filtrado dinámico de todas las visualizaciones
- Por defecto muestra las primeras 3 marcas

### Control 2: 💰 Rango de Precios (Slider)
- Selector de rango con valores mínimo y máximo
- Filtra productos dentro del rango de precios seleccionado
- Actualización en tiempo real de métricas y gráficos

### Control 3: 🌍 Temporada (Radio Buttons)
- Selección única de temporada (Spring, Summer, Autumn, Winter, o Todas)
- Análisis estacional de ventas
- Identificación de patrones temporales

## 📊 Visualizaciones Implementadas

### Visualización 1: Revenue por Marca
- **Tipo**: Gráfico de barras
- **Propósito**: Comparar el revenue total generado por cada marca
- **Insights**: Identificar marcas más rentables

### Visualización 2: Distribución de Ventas
- **Tipo**: Gráficos de pastel (dobles)
- **Propósito**: 
  - Distribución por categoría de producto
  - Distribución por temporada
- **Insights**: Entender la composición del portafolio

### Visualización 3: Precio vs Volumen de Ventas
- **Tipo**: Gráfico de dispersión (scatter plot)
- **Propósito**: Analizar la relación entre precio y volumen de ventas
- **Variables**: Tamaño = revenue, Color = sección
- **Insights**: Identificar sweet spots de precio-volumen

## 📈 Conclusiones del Análisis

### 1. **Desempeño por Marca** 🏆
- **Hallazgo**: Las marcas analizadas muestran diferentes niveles de revenue
- **Implicación**: Existe oportunidad de optimizar el portafolio de marcas
- **Recomendación**: Enfocar recursos en marcas de alto rendimiento

### 2. **Estacionalidad de Ventas** 🌍
- **Hallazgo**: Las ventas presentan patrones estacionales claros
- **Implicación**: Ciertas temporadas generan mayor volumen de ventas
- **Recomendación**: 
  - Ajustar inventario según la temporada
  - Planificar promociones en temporadas bajas
  - Anticipar demanda en temporadas altas

### 3. **Relación Precio-Volumen** 💰
- **Hallazgo**: No existe una correlación lineal perfecta entre precio y volumen
- **Observación**: Productos de precio medio tienden a tener mejor volumen
- **Insight Clave**: Los productos "Premium" (precio alto) tienen volumen más bajo pero pueden generar buen revenue
- **Recomendación**: 
  - Mantener balance entre productos de diferentes rangos de precio
  - Productos de precio medio ($20-$60) son el "sweet spot"
  - No descuidar productos premium por su alto margen

### 4. **Diversificación de Categorías** 📦
- **Hallazgo**: El portafolio está concentrado principalmente en "clothing"
- **Oportunidad**: Diversificar categorías de productos
- **Riesgo**: Alta dependencia en una sola categoría

### 5. **Segmentación por Sección** 👥
- **Hallazgo**: Diferencias en comportamiento entre secciones (MAN, WOMAN)
- **Insight**: Cada sección tiene características únicas de precio-volumen
- **Recomendación**: Estrategias de pricing diferenciadas por sección

### 6. **Eficiencia de Revenue** 💡
- **Métrica Clave**: Revenue = Precio × Volumen de Ventas
- **Hallazgo**: Los productos más rentables no siempre son los de mayor volumen
- **Estrategia**: Optimizar mix de productos para maximizar revenue total

## 🎯 Recomendaciones Estratégicas

1. **Optimización de Inventario**
   - Aumentar stock de productos de precio medio durante temporadas altas
   - Reducir inventario de productos de bajo rendimiento

2. **Estrategia de Pricing**
   - Revisar precios de productos fuera del rango óptimo
   - Considerar pricing dinámico por temporada

3. **Marketing y Promociones**
   - Campañas específicas por temporada
   - Promociones cruzadas entre categorías complementarias

4. **Expansión de Portfolio**
   - Diversificar categorías de productos
   - Explorar nuevos segmentos de mercado

## 📁 Estructura del Proyecto

```
proyecto_dashboard_ventas/
│
├── 01_descargar_dataset.py      # Script para descargar datos de Kaggle
├── 02_limpiar_dataset.py        # Script de limpieza y preparación
├── 03_dashboard.py              # Dashboard interactivo con Streamlit
├── README.md                    # Este archivo
│
├── data/
│   ├── raw/                     # Datos originales
│   │   └── business_sales_raw.csv
│   └── processed/               # Datos limpios
│       └── business_sales_clean.csv
│
└── .venv/                       # Entorno virtual de Python
```

## 🛠️ Tecnologías Utilizadas

- **Python 3.13**
- **Pandas**: Manipulación de datos
- **Plotly**: Visualizaciones interactivas
- **Streamlit**: Framework para dashboard web
- **KaggleHub**: Descarga de datasets

## 📊 Variables del Dataset

### Variables Originales:
- Product ID, Product Position, Promotion, Product Category
- Seasonal, Sales Volume, brand, name, description
- price, currency, terms, section, season, material, origin

### Variables Derivadas:
- **price_category**: Categorización de precios (Bajo, Medio, Alto, Premium)
- **sales_category**: Categorización de volumen (Bajo, Medio, Alto, Muy Alto)
- **revenue**: Ingreso estimado (price × Sales Volume)

## ✅ Proceso de Limpieza Aplicado

1. ✅ Eliminación de valores nulos (2 registros)
2. ✅ Verificación de duplicados (0 encontrados)
3. ✅ Conversión de tipos de datos categóricos
4. ✅ Creación de variables derivadas
5. ✅ Eliminación de columna URL (no relevante)
6. ✅ Validación de rangos numéricos

## 📌 Resultados Clave

- **20,250 productos** analizados
- **Revenue Total**: Variable según filtros aplicados
- **Rango de Precios**: $12 - $134.99
- **Volumen de Ventas**: 518 - 1,940 unidades por producto

---

## 👨‍💻 Autor
Proyecto desarrollado como parte del Deber 4 - Análisis de Datos

## 📅 Fecha
Diciembre 2025
