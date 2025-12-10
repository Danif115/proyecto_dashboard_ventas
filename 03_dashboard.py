"""
Dashboard Interactivo de Análisis de Ventas de Negocio
========================================================
Dashboard con 3 controles interactivos para análisis de ventas
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Configuración de la página
st.set_page_config(
    page_title="Dashboard de Ventas",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Título principal
st.title("📊 Dashboard de Análisis de Ventas de Negocio")
st.markdown("---")

# Cargar datos
@st.cache_data
def load_data():
    df = pd.read_csv("data/processed/business_sales_clean.csv")
    return df

try:
    df = load_data()
    
    # Sidebar - Controles Interactivos
    st.sidebar.header("🎛️ Controles Interactivos")
    st.sidebar.markdown("Personaliza tu análisis seleccionando los filtros:")
    
    # CONTROL 1: Filtro de Marca (Multiselect)
    st.sidebar.subheader("🏷️ Control 1: Selección de Marca")
    all_brands = sorted(df['brand'].unique())
    selected_brands = st.sidebar.multiselect(
        "Selecciona una o más marcas:",
        options=all_brands,
        default=all_brands[:3]  # Primeras 3 por defecto
    )
    
    # CONTROL 2: Slider de Rango de Precios
    st.sidebar.subheader("💰 Control 2: Rango de Precios")
    min_price = float(df['price'].min())
    max_price = float(df['price'].max())
    price_range = st.sidebar.slider(
        "Selecciona el rango de precios:",
        min_value=min_price,
        max_value=max_price,
        value=(min_price, max_price),
        step=5.0
    )
    
    # CONTROL 3: Selector de Temporada (Radio buttons)
    st.sidebar.subheader("🌍 Control 3: Temporada")
    season_option = st.sidebar.radio(
        "Selecciona la temporada:",
        options=["Todas", "Spring", "Summer", "Autumn", "Winter"]
    )
    
    # Aplicar filtros
    df_filtered = df.copy()
    
    if selected_brands:
        df_filtered = df_filtered[df_filtered['brand'].isin(selected_brands)]
    
    df_filtered = df_filtered[
        (df_filtered['price'] >= price_range[0]) & 
        (df_filtered['price'] <= price_range[1])
    ]
    
    if season_option != "Todas":
        df_filtered = df_filtered[df_filtered['season'] == season_option]
    
    # Métricas principales
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="📦 Total de Productos",
            value=f"{len(df_filtered):,}"
        )
    
    with col2:
        st.metric(
            label="💵 Revenue Total",
            value=f"${df_filtered['revenue'].sum():,.0f}"
        )
    
    with col3:
        st.metric(
            label="📈 Volumen Total de Ventas",
            value=f"{df_filtered['Sales Volume'].sum():,}"
        )
    
    with col4:
        st.metric(
            label="💰 Precio Promedio",
            value=f"${df_filtered['price'].mean():.2f}"
        )
    
    st.markdown("---")
    
    # VISUALIZACIÓN 1: Análisis de Revenue por Marca
    st.subheader("📊 Visualización 1: Revenue por Marca")
    
    revenue_by_brand = df_filtered.groupby('brand').agg({
        'revenue': 'sum',
        'Sales Volume': 'sum'
    }).reset_index().sort_values('revenue', ascending=False)
    
    fig1 = px.bar(
        revenue_by_brand,
        x='brand',
        y='revenue',
        title='Revenue Total por Marca',
        labels={'revenue': 'Revenue ($)', 'brand': 'Marca'},
        color='revenue',
        color_continuous_scale='Blues',
        text='revenue'
    )
    fig1.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
    fig1.update_layout(height=500)
    st.plotly_chart(fig1, use_container_width=True)
    
    # VISUALIZACIÓN 2: Distribución de Ventas por Categoría de Producto y Temporada
    st.markdown("---")
    st.subheader("📊 Visualización 2: Ventas por Categoría y Temporada")
    
    col1, col2 = st.columns(2)
    
    with col1:
        sales_by_category = df_filtered.groupby('Product Category')['Sales Volume'].sum().reset_index()
        fig2a = px.pie(
            sales_by_category,
            values='Sales Volume',
            names='Product Category',
            title='Distribución de Ventas por Categoría de Producto',
            hole=0.4
        )
        fig2a.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig2a, use_container_width=True)
    
    with col2:
        sales_by_season = df_filtered.groupby('season')['Sales Volume'].sum().reset_index()
        fig2b = px.pie(
            sales_by_season,
            values='Sales Volume',
            names='season',
            title='Distribución de Ventas por Temporada',
            hole=0.4,
            color_discrete_sequence=px.colors.sequential.RdBu
        )
        fig2b.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig2b, use_container_width=True)
    
    # VISUALIZACIÓN 3: Análisis de Precio vs Volumen de Ventas
    st.markdown("---")
    st.subheader("📊 Visualización 3: Relación Precio vs Volumen de Ventas")
    
    fig3 = px.scatter(
        df_filtered,
        x='price',
        y='Sales Volume',
        color='section',
        size='revenue',
        hover_data=['brand', 'Product Category', 'season'],
        title='Relación entre Precio y Volumen de Ventas (tamaño = revenue)',
        labels={'price': 'Precio ($)', 'Sales Volume': 'Volumen de Ventas', 'section': 'Sección'},
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig3.update_layout(height=600)
    st.plotly_chart(fig3, use_container_width=True)
    
    # Tabla de datos
    st.markdown("---")
    st.subheader("📋 Tabla de Datos Filtrados")
    
    # Mostrar columnas seleccionadas
    display_columns = ['Product ID', 'brand', 'Product Category', 'section', 'season', 
                      'price', 'Sales Volume', 'revenue', 'price_category', 'sales_category']
    
    st.dataframe(
        df_filtered[display_columns].head(100),
        use_container_width=True,
        height=400
    )
    
    # Estadísticas adicionales
    st.markdown("---")
    st.subheader("📈 Estadísticas Detalladas")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**Top 5 Productos por Revenue**")
        top_products = df_filtered.nlargest(5, 'revenue')[['name', 'revenue', 'brand']]
        for idx, row in top_products.iterrows():
            st.write(f"• {row['brand']}: ${row['revenue']:,.0f}")
    
    with col2:
        st.markdown("**Distribución por Sección**")
        section_dist = df_filtered['section'].value_counts()
        for section, count in section_dist.items():
            st.write(f"• {section}: {count} productos")
    
    with col3:
        st.markdown("**Distribución por Material**")
        material_dist = df_filtered['material'].value_counts().head(5)
        for material, count in material_dist.items():
            st.write(f"• {material}: {count} productos")
    
    # Footer con información de filtros aplicados
    st.markdown("---")
    st.info(f"""
    **Filtros Aplicados:**
    - Marcas: {', '.join(selected_brands) if selected_brands else 'Ninguna'}
    - Rango de Precios: ${price_range[0]:.2f} - ${price_range[1]:.2f}
    - Temporada: {season_option}
    - Total de productos mostrados: {len(df_filtered):,} de {len(df):,}
    """)
    
except FileNotFoundError:
    st.error("⚠️ No se encontró el archivo de datos. Por favor ejecuta primero los scripts de descarga y limpieza.")
    st.info("Ejecuta en orden: 01_descargar_dataset.py y 02_limpiar_dataset.py")
