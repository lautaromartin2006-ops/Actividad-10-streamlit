import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

#Cargar CSV
ferro = pd.read_csv('ferrocarril.csv')

st.title("Parte 4 - Análisis por Línea Ferroviaria")

#Conteo
conteo = ferro['ferrocaril'].value_counts()

st.subheader("Cantidad de estaciones por línea ferroviaria")
st.write(conteo)

#Gráfico
fig, ax = plt.subplots()
conteo.plot(kind='bar', ax=ax)
ax.set_xlabel("Línea ferroviaria")
ax.set_ylabel("Cantidad de estaciones")
ax.set_title("Estaciones por línea ferroviaria")

st.pyplot(fig)