import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------------------------------------------------------
# CONFIGURACIÓN GENERAL
# ----------------------------------------------------------------------------
st.set_page_config(
    page_title="TUP - Seguimiento Académico COM3",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Seguimiento Académico - Tecnicatura en Programación")
st.caption("Comisión COM3 · Grupo 1 · Panel de monitoreo para docentes y tutores")
st.divider()


# ----------------------------------------------------------------------------
# CARGA DE DATOS (con caché para no releer el CSV en cada interacción)
# ----------------------------------------------------------------------------
@st.cache_data
def cargar_datos(path="datos_limpios.csv"):
    df = pd.read_csv(path)
    return df


def filtrar_datos(df, comisiones, turno, ciudad, estado, rango_edad):
    """Aplica todos los filtros del sidebar sobre el dataframe original."""
    df_f = df[df["Comision"].isin(comisiones)]

    if turno != "Todos":
        df_f = df_f[df_f["Turno"] == turno]

    if ciudad != "Todas":
        df_f = df_f[df_f["Ciudad"] == ciudad]

    if estado != "Todos":
        df_f = df_f[df_f["Estado"] == estado]

    df_f = df_f[(df_f["Edad"] >= rango_edad[0]) & (df_f["Edad"] <= rango_edad[1])]

    return df_f


def calcular_kpis(df_f):
    """Devuelve un diccionario con los indicadores principales ya calculados."""
    total = len(df_f)

    if total == 0:
        return {"total": 0, "promedio": 0, "aprobacion": 0, "riesgo": 0}

    promedio = df_f["Nota Final"].mean()
    aprobacion = (df_f["Estado"] == "Aprobado").mean() * 100
    # Definimos "en riesgo" igual que en la conclusión del Hito 5:
    # constancia menor a 0.5 todavía no se le considera libre/desaprobado
    riesgo = (df_f["Indice_Constancia"] < 0.5).mean() * 100

    return {"total": total, "promedio": promedio, "aprobacion": aprobacion, "riesgo": riesgo}


# ----------------------------------------------------------------------------
# CUERPO PRINCIPAL
# ----------------------------------------------------------------------------
try:
    df = cargar_datos()

    # --- Sidebar: filtros ---------------------------------------------------
    st.sidebar.header("🔍 Filtros")

    comisiones_sel = st.sidebar.multiselect(
        "Comisión",
        options=sorted(df["Comision"].unique()),
        default=sorted(df["Comision"].unique())
    )

    turno_sel = st.sidebar.selectbox(
        "Turno",
        options=["Todos"] + sorted(df["Turno"].unique())
    )

    ciudad_sel = st.sidebar.selectbox(
        "Ciudad",
        options=["Todas"] + sorted(df["Ciudad"].unique())
    )

    estado_sel = st.sidebar.selectbox(
        "Estado del alumno",
        options=["Todos"] + sorted(df["Estado"].unique())
    )

    edad_min, edad_max = int(df["Edad"].min()), int(df["Edad"].max())
    rango_edad_sel = st.sidebar.slider(
        "Rango de edad",
        min_value=edad_min,
        max_value=edad_max,
        value=(edad_min, edad_max)
    )

    st.sidebar.divider()
    st.sidebar.caption("TPI Análisis de Datos · Hito 4")

    df_filtrado = filtrar_datos(df, comisiones_sel, turno_sel, ciudad_sel, estado_sel, rango_edad_sel)
    kpis = calcular_kpis(df_filtrado)

    # --- KPIs -----------------------------------------------------------
    st.subheader("Indicadores generales")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Alumnos filtrados", kpis["total"])
    col2.metric("Promedio Nota Final", f"{kpis['promedio']:.2f}")
    col3.metric("Tasa de aprobación", f"{kpis['aprobacion']:.1f}%")
    col4.metric("Alumnos en riesgo*", f"{kpis['riesgo']:.1f}%")
    st.caption("*Riesgo = Índice de Constancia menor a 0.5 (entregó 0 o 1 de los 3 TPs)")

    st.divider()

    # --- Gráficos -------------------------------------------------------
    if kpis["total"] > 0:
        st.subheader("Análisis visual")

        fila1_izq, fila1_der = st.columns(2)

        with fila1_izq:
            st.markdown("**Distribución de Notas Finales**")
            fig1, ax1 = plt.subplots(figsize=(7, 4))
            sns.histplot(df_filtrado["Nota Final"], bins=15, kde=True, color="teal", ax=ax1)
            ax1.axvline(x=6, color="crimson", linestyle="--", label="Aprobación (6.0)")
            ax1.set_xlabel("Nota Final")
            ax1.set_ylabel("Cantidad de alumnos")
            ax1.legend()
            st.pyplot(fig1)

        with fila1_der:
            st.markdown("**Promedio de Nota Final por Comisión y Turno**")
            fig2, ax2 = plt.subplots(figsize=(7, 4))
            pivot = df_filtrado.pivot_table(values="Nota Final", index="Comision", columns="Turno", aggfunc="mean")
            sns.heatmap(pivot, annot=True, cmap="YlOrRd_r", fmt=".2f", linewidths=0.5, ax=ax2)
            ax2.set_xlabel("Turno")
            ax2.set_ylabel("Comisión")
            st.pyplot(fig2)

        fila2_izq, fila2_der = st.columns(2)

        with fila2_izq:
            st.markdown("**Constancia en la entrega de TPs vs. Estado final**")
            fig3, ax3 = plt.subplots(figsize=(7, 4))
            sns.boxplot(
                data=df_filtrado, x="TPs_Entregados", y="Nota_Parcial",
                hue="TPs_Entregados", palette="crest", legend=False, ax=ax3
            )
            ax3.set_xlabel("TPs entregados")
            ax3.set_ylabel("Nota del parcial")
            st.pyplot(fig3)

        with fila2_der:
            st.markdown("**Alumnos por Estado y Ciudad**")
            fig4, ax4 = plt.subplots(figsize=(7, 4))
            conteo = df_filtrado.groupby(["Ciudad", "Estado"]).size().unstack(fill_value=0)
            conteo.plot(
                kind="bar", stacked=True, ax=ax4,
                color={"Aprobado": "#2a9d8f", "Desaprobado": "#e76f51", "Libre": "#264653"}
            )
            ax4.set_xlabel("Ciudad")
            ax4.set_ylabel("Cantidad de alumnos")
            ax4.legend(title="Estado")
            plt.xticks(rotation=30, ha="right")
            st.pyplot(fig4)

    else:
        st.warning("No hay alumnos que coincidan con los filtros seleccionados.")

    # --- Tabla de detalle -------------------------------------------------
    st.divider()
    st.subheader("Detalle de alumnos filtrados")
    columnas_mostrar = [
        "ID_Alumno", "Comision", "Turno", "Ciudad", "Edad",
        "Nota Final", "Estado", "Indice_Constancia"
    ]
    st.dataframe(df_filtrado[columnas_mostrar], use_container_width=True, hide_index=True)

except FileNotFoundError:
    st.error("No se encontró 'datos_limpios.csv'. Verificá que el archivo esté en la misma carpeta que dashboard.py.")
