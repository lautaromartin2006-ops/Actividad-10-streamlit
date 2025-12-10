import streamlit as st
import pandas as pd

import streamlit as st
import matplotlib.pyplot as plt


ferro = pd.read_csv('ferrocarril.csv')
st.title("Gráfico")
st.markdown("""
### ¿Qué muestra este gráfico?

Este gráfico representa la cantidad de estaciones ferroviarias agrupadas según el distrito.  
Sirve para visualizar en qué zonas del país hay mayor presencia de estaciones y detectar patrones de concentración o dispersión dentro del sistema ferroviario argentino.
""")
fig, ax = plt.subplots()

# Crear el gráfico de barras
conteo_tipos = ferro['nombre_del_distrito'].value_counts()
conteo_tipos.plot(kind='bar', ax=ax, color='skyblue')

# Agregar etiquetas y título coherentes con los datos
ax.set_xlabel('Distrito')
ax.set_ylabel('Cantidad de estaciones')
ax.set_title('Cantidad de estaciones ferroviarias por distrito')

# Mostrar el gráfico
st.pyplot(fig)

