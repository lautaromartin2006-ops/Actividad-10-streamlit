import pandas as pd
import streamlit as st

ferro =  pd.read_csv('ferrocarril.csv')
st.title("Parte 1")
st.header("Datos que encontraron")
filas, columnas = ferro.shape
with st.expander("¿Cuántas filas y columnas tiene el dataset?"):
    filas, columnas = ferro.shape
    st.write(f'Tiene { filas} filas y {columnas} columnas')
    
    
nombres_ubic = ferro['nombre_del_distrito'].unique()
cant_ubic = len(ferro['nombre_del_distrito'].unique())

with st.expander("¿Cuántos son los valores únicos de la columna **nombre_del_distrito**?"):
    st.write(cant_ubic)
with st.expander("¿Cuáles son los valores únicos de la columna **nombre_del_distrito**?"):
    st.write(nombres_ubic)
with st.expander("¿Cuáles son los nombres de las columnas ?"):
   
    st.write(ferro.columns)

    