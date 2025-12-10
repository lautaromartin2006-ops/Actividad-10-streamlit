import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Título principal
st.title("Ferrocarriles de Argentina")
st.markdown("""
### ¿De qué trata este conjunto de datos?

Este proyecto trabaja con un dataset de estaciones ferroviarias de Argentina.  
Cada fila representa una estación y contiene información básica como:

- *Nombre del distrito* donde se ubica la estación.  
- *Nombre de la línea ferroviaria* a la que pertenece (ferrocaril).  
- *Coordenadas geográficas* (latitud y longitud), necesarias para ubicar cada punto en el mapa.  
- *Número de ruta*, que indica la línea o sector dentro del sistema ferroviario.  

El objetivo del proyecto es visualizar, analizar y explorar cómo se distribuyen las estaciones en el territorio argentino, observando cuántas hay por línea y cómo se ven ubicadas en un mapa.
""")
st.write("Aplicación interactiva para explorar datos del sistema ferroviario argentino.")

# Cargar el dataset
df = pd.read_csv("ferrocarril.csv")

# Mostrar los primeros registros
st.subheader("Vista previa de los datos")
st.dataframe(df.head())

# Mostrar información general del dataset
st.subheader("Información general")
st.write(f"Cantidad de filas: {df.shape[0]}")
st.write(f"Cantidad de columnas: {df.shape[1]}")

# Selección de columna para análisis
st.subheader("Explorar columnas numéricas")
columnas_numericas = df.select_dtypes(include=['int64', 'float64']).columns.tolist()

if columnas_numericas:
    col = st.selectbox("Elegí una columna numérica para ver su distribución:", columnas_numericas)
    fig, ax = plt.subplots()
    ax.hist(df[col].dropna(), bins=20)
    ax.set_xlabel(col)
    ax.set_ylabel("Frecuencia")
    ax.set_title(f"Distribución de {col}")
    st.pyplot(fig)
else:
    st.warning("No hay columnas numéricas para graficar.")

# Filtrado por provincia o línea 
if "Provincia" in df.columns:
    st.subheader("Filtrar por provincia")
    provincia = st.selectbox("Seleccioná una provincia:", df["Provincia"].dropna().unique())
    st.dataframe(df[df["Provincia"] == provincia])
elif "Línea" in df.columns:
    st.subheader("Filtrar por línea ferroviaria")
    linea = st.selectbox("Seleccioná una línea:", df["Línea"].dropna().unique())
    st.dataframe(df[df["Línea"] == linea])
else:
    st.info("No se encontraron columnas de ubicación o línea para filtrar.")

# Mapa si hay coordenadas
if "lat" in df.columns and "lng" in df.columns:
    st.subheader("Mapa de estaciones o tramos")
    st.map(df[["lat", "lng"]])
else:
    st.info("No se encontraron coordenadas geográficas para mostrar el mapa.")
