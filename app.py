# ==========================================
# TAREA 4 - DASHBOARD LIFE EXPECTANCY
# Universidad Nacional Abierta y a Distancia
# ==========================================

# 1. Importar librerías
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Configuración de la página
st.set_page_config(
    page_title="Life Expectancy Dashboard",
    page_icon="🌍",
    layout="wide"
)

# ==========================================
# PERSONALIZACION DEL DISEÑO
# ==========================================

st.markdown("""
<style>

/* Fondo principal */
.stApp {
background-color: #F1F5F9;
}

/* Encabezados */
h1 {
color: #17365D;
font-weight: 800;
}

h2 {
color: #24527A;
font-weight: 700;
}

h3 {
color: #24527A;
}

/* Tarjetas de indicadores */
[data-testid="stMetric"] {
background-color: #FFFFFF;
padding: 25px;
border-radius: 15px;
border-left: 5px solid #2878B5;
box-shadow: 0px 4px 10px rgba(0,0,0,0.08);
}

/* Valores de las métricas */
[data-testid="stMetricValue"] {
color: #17365D;
font-size: 30px;
font-weight: bold;
}

/* Barra lateral */
[data-testid="stSidebar"] {
background-color: #E2EBF3;
}

/* Botones */
.stButton > button {
background-color: #24527A;
color: white;
border-radius: 8px;
border: none;
}

/* Separadores */
hr {
border-color: #CBD5E1;
}

</style>
""", unsafe_allow_html=True)

# 3.Cargar y preparar los datos
@st.cache_data
def cargar_datos():
    # Leer el archivo CSV
    df = pd.read_csv("Life Expectancy Data.csv")

    # Limpiar espacios al inicio y al final de los nombres
    df.columns = df.columns.str.strip()

    # Eliminar registros sin esperanza de vida
    df = df.dropna(subset=["Life expectancy"])

    return df
df = cargar_datos()

# 4. Título y presentación
st.title("🌍 Life Expectancy: Global Health and Development")

st.markdown(""" ### Análisis de la esperanza de vida a nivel mundial

Este dashboard presenta información sobre la esperanza de vida y su relación con diferentes indicadores de salud y educación en países de todo el mundo durante el periodo 2000 y 2015. """)

st.divider()

# 5. Filtros interactivos
st.sidebar.header("🔎 Filtros de exploración")

# Filtro por estado de desarrollo
estados = ["Todos"] + sorted(df["Status"].dropna().unique().tolist())

estado_seleccionado = st.sidebar.selectbox("Estado de desarrollo:", estados)

# Filtro por rango de años
anio_min = int(df["Year"].min())
anio_max = int(df["Year"].max())

anios = st.sidebar.slider(
    "Selecciona el periodo:",
    min_value=anio_min,
    max_value=anio_max,
    value=(anio_min, anio_max)
)

# Filtro por esperanza de vida

vida_min = float(df["Life expectancy"].min())
vida_max = float(df["Life expectancy"].max())

rango_vida = st.sidebar.slider(
    "Esperanza de vida (años):",
    min_value=vida_min,
    max_value=vida_max,
    value=(vida_min, vida_max)
)

# 6. Aplicar filtros
df_filtrado = df.copy()

if estado_seleccionado != "Todos":
    df_filtrado = df_filtrado[
        df_filtrado["Status"] == estado_seleccionado
    ]

df_filtrado = df_filtrado[
    (df_filtrado["Year"] >= anios[0]) &
    (df_filtrado["Year"] <= anios[1])
]

df_filtrado = df_filtrado[
    (df_filtrado["Life expectancy"] >= rango_vida[0]) & 
    (df_filtrado["Life expectancy"] <= rango_vida[1])
]

# 7. Indicadores principales
st.subheader("📊 Indicadores principales")

col1, col2, col3 = st.columns(3)

if not df_filtrado.empty:
    promedio = df_filtrado["Life expectancy"].mean()

    desviacion = df_filtrado["Life expectancy"].std()

    registros = len(df_filtrado)

    col1.metric(
        "Esperanza de vida promedio",
        f"{promedio:.2f} años"
    )

    col2.metric(
        "Desviación estándar",
        f"{desviacion:.2f}"
    )

    col3.metric(
        "Registros analizados",
        f"{registros:,}"
    )

else:
    st.warning("No hay registros para los filtros seleccionados.")

st.divider()

# 8. Exploración de datos
st.subheader("📋 Exploración de datos")

st.write(
    "Consulta los registros del dataset según los filtros seleccionados."
)

with st.expander("📋 Consultar datos del análisis", expanded=False):

    st.write(
        "El conjunto de datos comprende 16 registros por país, "
        "correspondientes a los años 2000–2015. Además, incluye "
        "32 países clasificados como desarrollados. "
        "Los demás países pertenecen al grupo en desarrollo."
    )

    st.dataframe(
        df_filtrado,
        use_container_width=True,
        hide_index=True
)

# ==========================================
# 9. VISUALIZACIONES DEL ANALISIS
# ==========================================

st.divider()

st.header("📈 Visualización de resultados")

if not df_filtrado.empty:

    # ======================================
    # PRIMERA FILA: GRAFICOS 1 Y 2
    # ======================================

    col1, col2 = st.columns(2)

    # GRAFICO 1: Escolaridad vs esperanza de vida

    with col1: 
        
        st.subheader("1. Escolaridad vs. esperanza de vida")
        
        datos_scatter = df_filtrado.dropna(subset=["Schooling", "Life expectancy", "Status"])

        # Excluir escolaridad igual a cero por considerarse dato faltante
        datos_scatter = datos_scatter[datos_scatter["Schooling"] > 0]
        
        fig1, ax1 = plt.subplots(figsize=(7.5, 4))
        
        sns.scatterplot(
        data=datos_scatter,
        x="Schooling",
        y="Life expectancy",
        hue="Status",
        alpha=0.6,
        ax=ax1
    )
        
        ax1.set_title("Relación entre escolaridad y esperanza de vida")
        ax1.set_xlabel("Años de escolaridad")
        ax1.set_ylabel("Esperanza de vida (años)")

        plt.tight_layout()
        st.pyplot(fig1, use_container_width=True)
        plt.close(fig1)

        # Conclusión dinámica
        if len(datos_scatter) > 1:
            corr_grafico = datos_scatter["Schooling"].corr(datos_scatter["Life expectancy"])
            st.info(
                f"📌 Conclusión: La correlación es de {corr_grafico:.2f}. "
                "Los países con mayor escolaridad tienden a presentar "
                "una mayor esperanza de vida. Esta relación no implica causalidad."
            )

    # --------------------------------------
    # GRAFICO 2: Evolución temporal
    # --------------------------------------

    with col2:
        
        st.subheader("2. Evolución de la esperanza de vida")
        
        datos_temporales = (
        df_filtrado.groupby(["Year", "Status"])["Life expectancy"].mean().reset_index()
    )
        
        fig2, ax2 = plt.subplots(figsize=(9, 5))
        
        sns.lineplot(
        data=datos_temporales,
        x="Year",
        y="Life expectancy",
        hue="Status",
        marker="o",
        ax=ax2
    )
        
        ax2.set_title("Evolución de la esperanza de vida por año")
        ax2.set_xlabel("Año")
        ax2.set_ylabel("Esperanza de vida promedio")

        plt.tight_layout()
        st.pyplot(fig2, use_container_width=True)
        plt.close(fig2)

        # Conclusión dinámica
        if not datos_temporales.empty:
            st.info(
                "📌 Conclusión: La gráfica permite comparar cómo evoluciona "
                "la esperanza de vida promedio de los países desarrollados "
                "y en desarrollo durante el periodo seleccionado."
            )
    # --------------------------------------
    # GRAFICO 3: Distribución por desarrollo
    # --------------------------------------

    st.subheader("3. Distribución de la esperanza de vida")

    # Crear dos columnas para mantener la misma distribución
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        
        fig3, ax3 = plt.subplots(figsize=(8, 5))
        
        datos_boxplot = df_filtrado.copy()

        datos_boxplot["Grupo de países"] = datos_boxplot["Status"].map({
            "Developing": "Países en desarrollo",
            "Developed": "Países desarrollados"
        })

        sns.boxplot(
            data=datos_boxplot,
            x="Grupo de países",
            y="Life expectancy",
            order=["Países en desarrollo", "Países desarrollados"],
            ax=ax3
        )
        
        ax3.set_title("Esperanza de vida según grupo de países")
        ax3.set_xlabel("Grupo de países")
        ax3.set_ylabel("Esperanza de vida (años)")

        plt.tight_layout()
        st.pyplot(fig3, use_container_width=True)
        plt.close(fig3)

        # Conclusión dinámica
        medianas = datos_boxplot.groupby("Grupo de países")["Life expectancy"].median()

        if len(medianas) == 2:
            st.info(
                f"📌 Conclusión: La mediana de esperanza de vida es de "
                f"{medianas['Países desarrollados']:.2f} años en los países "
                f"desarrollados, frente a {medianas['Países en desarrollo']:.2f} "
                "años en los países en desarrollo."
            )

else:
    st.warning("No hay suficientes registros para generar las visualizaciones.")

# ==========================================
# 10. VALIDACION ESTADISTICA
# ==========================================

from scipy.stats import ttest_ind

st.divider()

st.header("📊 Validación estadística")
st.subheader("Comparación de esperanza de vida")
st.info(
    "La comparación estadística considera ambos grupos de países "
    "(desarrollados y en desarrollo) dentro del periodo seleccionado, "
    "independientemente del filtro de estado de desarrollo."
)

# Utilizamos ambos grupos para realizar la comparación.
# Se respeta el rango de años seleccionado

datos_test = df[
    (df["Year"] >= anios[0]) &
    (df["Year"] <= anios[1])
].copy()

# Separar los grupos

desarrollados = datos_test.loc[
datos_test["Status"] == "Developed", "Life expectancy"
].dropna()

desarrollo = datos_test.loc[
    datos_test["Status"] == "Developing", "Life expectancy"
].dropna()

# Aplicar prueba t de Welch
if len(desarrollados) > 1 and len(desarrollo) > 1:

    resultado = ttest_ind(
        desarrollados, 
        desarrollo, 
        equal_var=False)

    promedio_desarrollados = desarrollados.mean()
    promedio_desarrollo = desarrollo.mean()

    diferencia = promedio_desarrollados - promedio_desarrollo

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Promedio desarrollados",
        f"{promedio_desarrollados:.2f} años"
    )

    col2.metric(
        "Promedio en desarrollo",
        f"{promedio_desarrollo:.2f} años"
    )

    col3.metric(
        "Diferencia entre grupos",
        f"{diferencia:.2f} años"
    )

    st.write(f"**Estadístico t:** {resultado.statistic:.4f}")

    if resultado.pvalue < 0.001:
        st.write("**Valor p:** < 0.001")
    else:
        st.write(f"**Valor p:** {resultado.pvalue:.4f}")
     # Interpretación estadística

    if resultado.pvalue < 0.05:
        st.success(
            "Existe una diferencia estadísticamente significativa "
            "entre la esperanza de vida promedio de ambos grupos."
        )
    else:
        st.info(
            "No se encontró evidencia estadística suficiente "
            "para afirmar que existen diferencias entre los grupos."
        )

        st.markdown("""
        **Interpretación:**
        
        La prueba t de welch permite determinar si la diferencia observada entre los promedios de esperanza de vida de los países desarrollados y en desarrollo es estadísticamente significativa. 
        
        Se utiliza un nivel de significancia del 5% (α = 0.05).
        """)

else:
    st.warning(
        "No hay suficientes observaciones para realizar la prueba."
    )

    # ==========================================
# 11. HALLAZGOS Y NARRATIVA ANALITICA
# ==========================================

st.divider()

st.header("💡 Hallazgos y conclusiones")

if not df_filtrado.empty:
    # La comparación de promedios usa la misma base que la prueba t de Welch:
    # ambos grupos y únicamente el rango de años seleccionado.
    # Así, los promedios narrados coinciden con los indicadores estadísticos.
    promedios_comparacion = datos_test.groupby("Status")["Life expectancy"].mean()

    datos_escolaridad = df_filtrado.dropna(
        subset=["Schooling", "Life expectancy"]
    )
    # Excluir registros con escolaridad igual a cero,
    # porque se consideran valores faltantes.

    datos_escolaridad = datos_escolaridad[datos_escolaridad["Schooling"] > 0]

    correlacion_escolaridad = (
        datos_escolaridad["Schooling"].corr(datos_escolaridad["Life expectancy"])
        if len(datos_escolaridad) > 1 else float("nan")
    )

    if "Adult Mortality" in df_filtrado.columns:
        datos_mortalidad = df_filtrado.dropna(
            subset=["Adult Mortality", "Life expectancy"]
        )

        correlacion_mortalidad = (
            datos_mortalidad["Adult Mortality"].corr(datos_mortalidad["Life expectancy"])
            if len(datos_mortalidad) > 1 else float("nan")
        )

    else:
        correlacion_mortalidad = float("nan")

    st.markdown("### 1. ¿Qué analicé?")
    st.write(
    f"Se analizó la esperanza de vida de los países para el periodo "
    f"{anios[0]}–{anios[1]}, considerando los filtros seleccionados. "
    "El análisis incluye indicadores relacionados con salud, educación "
    "y estado de desarrollo."

)

    st.markdown("### 2. ¿Qué encontré?")
    st.caption(
        "Los promedios comparativos usan ambos grupos dentro del periodo seleccionado, "
        "igual que la prueba t. No dependen de los filtros de estado de desarrollo "
        "ni del rango de esperanza de vida."
    )

    if "Developed" in promedios_comparacion.index and "Developing" in promedios_comparacion.index:
        st.write(
            f"En el periodo seleccionado, los países desarrollados registran una "
            f"esperanza de vida promedio de {promedios_comparacion['Developed']:.2f} años, "
            f"frente a {promedios_comparacion['Developing']:.2f} años en los países en desarrollo."
    )
    else:
        st.write(
            "No hay suficientes observaciones de ambos grupos en el periodo seleccionado "
            "para realizar la comparación."
    )

    if pd.notna(correlacion_escolaridad):
        st.write(
            f"La correlación entre escolaridad y esperanza de vida es "
            f"{correlacion_escolaridad:.2f} en los registros filtrados."
        )
    else:
        st.write("No hay suficientes datos completos para calcular la correlación con escolaridad.")

    if pd.notna(correlacion_mortalidad):
        st.write(
            f"La correlación entre mortalidad adulta y esperanza de vida es "
            f"{correlacion_mortalidad:.2f} en los registros filtrados."
            )

    st.markdown("### 3. ¿Qué significa?")
    st.write(
        "Se encontró una relación positiva entre los años de escolaridad "
        f"y la esperanza de vida, con una correlación de "
        f"{correlacion_escolaridad:.2f} en los registros filtrados. "
        "Esto significa que, en general, los países con mayores niveles "
        "de escolaridad tienden a presentar una mayor esperanza de vida. "
        "Este resultado muestra que la educación está asociada con mejores "
        "condiciones de bienestar y desarrollo de la población. Sin embargo, "
        "esta relación no significa que una mayor escolaridad sea, por sí sola, "
        "la causa de una mayor esperanza de vida, ya que también pueden "
        "intervenir otros factores, como el acceso a los servicios de salud "
        "y las condiciones socioeconómicas."
)

    st.markdown("### 4. ¿Qué se recomendaría?")
    st.write(
        "Se recomienda considerar conjuntamente los indicadores educativos "
        "y de salud al evaluar el desarrollo de una población. También es "
        "importante analizar factores como el acceso a los servicios de salud "
        "y las condiciones socioeconómicas para orientar decisiones basadas "
        "en evidencia."
    )
else:
    st.info("Selecciona filtros que incluyan registros para generar los hallazgos.")