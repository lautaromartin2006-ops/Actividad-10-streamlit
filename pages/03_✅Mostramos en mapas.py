import folium
import streamlit as st
import pandas as pd

try:
    from streamlit_folium import st_folium
    usar_st_folium = True
except Exception:
    from streamlit_folium import folium_static
    usar_st_folium = False

def generar_mapa():
    attr = (
        '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> '
        'contributors, &copy; <a href="https://cartodb.com/attributions">CartoDB</a>'
    )
    tiles = (
        "https://wms.ign.gob.ar/geoserver/gwc/service/tms/1.0.0/"
        "capabaseargenmap@EPSG%3A3857@png/{z}/{x}/{-y}.png"
    )
    m = folium.Map(
        location=(-38.4, -63.6),
        zoom_start=5,
        tiles=tiles,
        attr=attr,
        control_scale=True
    )
    return m

#cargar datos
ferro = pd.read_csv("ferrocarril.csv")

st.title("Mapa ferroviario")

ferros_unicos = ferro["ferrocaril"].dropna().unique()

col_filtros, col_mapa = st.columns([0.28, 0.72])

with col_filtros:
    st.subheader("Filtrar por línea ferroviaria")
    checks = {}
    for f in ferros_unicos:
        checks[f] = st.checkbox(f, value=True)

seleccionados = [f for f in ferros_unicos if checks.get(f)]

if len(seleccionados) == 0:
    df_filtrado = ferro.iloc[0:0]  
    with col_mapa:
        st.warning("No hay líneas seleccionadas. Marcá al menos una casilla para ver estaciones.")
else:
    df_filtrado = ferro[ferro["ferrocaril"].isin(seleccionados)]

mapa = generar_mapa()

if "latitud" in ferro.columns and "longitud" in ferro.columns:
    for _, row in df_filtrado.iterrows():
        popup_texto = (
            f"<b>Distrito:</b> {row.get('nombre_del_distrito', '-') }<br>"
            f"<b>Ferrocarril:</b> {row.get('ferrocaril', '-') }"
        )
        folium.Marker(
            location=[row["latitud"], row["longitud"]],
            popup=popup_texto,
            icon=folium.Icon(color="blue", icon="train", prefix="fa")
        ).add_to(mapa)
else:
    with col_mapa:
        st.error("El CSV no contiene las columnas 'latitud' y 'longitud'.")

with col_mapa:
    if usar_st_folium:
        st_folium(mapa, width=900, height=600)
    else:
        folium_static(mapa)
