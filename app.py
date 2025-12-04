import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# Configuración de la página
# -----------------------------
st.set_page_config(page_title="Violencia de Género en México", page_icon="📊", layout="wide")

# -----------------------------
# Cargar datos
# -----------------------------
@st.cache_data
def cargar_datos():
    return pd.read_csv("violencia_genero_mexico.csv")

df = cargar_datos()

# -----------------------------
# Sidebar: filtros
# -----------------------------
st.sidebar.header("Filtros")
años = st.sidebar.multiselect("Selecciona años", df["Año"].unique(), default=df["Año"].unique())

# Filtrar datos
df_filtrado = df[df["Año"].isin(años)]

# -----------------------------
# KPIs
# -----------------------------
st.title("📊 Dashboard: Violencia de Género en México (2020–2025)")
col1, col2, col3 = st.columns(3)
col1.metric("Total Feminicidios", int(df_filtrado["Feminicidios"].sum()))
col2.metric("Casos de Violencia Familiar", int(df_filtrado["Violencia_Familiar"].sum()))
col3.metric("Casos de Violencia Sexual", int(df_filtrado["Violencia_Sexual"].sum()))

# -----------------------------
# Gráficos
# -----------------------------
tab1, tab2, tab3 = st.tabs(["Tendencias", "Comparación", "Distribución"])

with tab1:
    st.subheader("Tendencia por año")
    fig = px.line(df_filtrado, x="Año", y=["Feminicidios","Violencia_Familiar","Violencia_Sexual"],
                  markers=True, title="Evolución de los indicadores")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("Comparación por indicador")
    fig = px.bar(df_filtrado.melt(id_vars="Año", var_name="Indicador", value_name="Casos"),
                 x="Año", y="Casos", color="Indicador", barmode="group",
                 title="Comparación anual de indicadores")
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.subheader("Distribución de casos")
    fig = px.box(df_filtrado.melt(id_vars="Año", var_name="Indicador", value_name="Casos"),
                 x="Indicador", y="Casos", color="Indicador",
                 title="Distribución de casos por indicador")
    st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# Tabla y exportación
# -----------------------------
st.subheader("Datos filtrados")
st.dataframe(df_filtrado, use_container_width=True)

csv = df_filtrado.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Descargar CSV filtrado", csv, "violencia_filtrada.csv", "text/csv")