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

Este dashboard presenta información sobre la esperanza de vida y su relación con diferentes indicadores de salud, educación y desarrollo económico de los países entre 2000 y 2015. """)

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
        
        st.pyplot(fig1)
        plt.close(fig1)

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
        
        st.pyplot(fig2)
        plt.close(fig2)

    # --------------------------------------
    # GRAFICO 3: Distribución por desarrollo
    # --------------------------------------

    st.subheader("3. Distribución de la esperanza de vida")

    # Crear dos columnas para mantener la misma distribución
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        
        fig3, ax3 = plt.subplots(figsize=(8, 5))
        
        sns.boxplot(
        data=df_filtrado,
        x="Status",
        y="Life expectancy",
        ax=ax3
    )
        
        ax3.set_title("Esperanza de vida según estado de desarrollo")
        ax3.set_xlabel("Estado de desarrollo")
        ax3.set_ylabel("Esperanza de vida (años)")

        plt.tight_layout()
        st.pyplot(fig3, use_container_width=True)
        plt.close(fig3)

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

st.markdown("""
### 1. ¿Qué analicé?

Se estudió la esperanza de vida de diferentes países durante el periodo 2000-2015, utilizando información relacionada con indicadores de salud, educación y desarrollo económico.
El propósito fue identificar cómo se relacionan estos factores con la esperanza de vida y reconocer las diferencias existentes entre países desarrollados y países en desarrollo.

### 2. ¿Qué encontré?

Los resultados muestran diferencias importantes entre los grupos de países. En promedio, los países desarrollados registraron una esperanza de vida de 79.20 años, mientras que los países en desarrollo presentaron un promedio de 67.11 años.
También se identificó una relación positiva entre los años de escolaridad y la esperanza de vida. La correlación observada fue de aproximadamente 0.75.
Por otra parte, la mortalidad adulta presentó una relación negativa con la esperanza de vida, lo que indica que los países con mayores niveles de mortalidad adulta tienden a registrar una menor esperanza de vida.

### 3. ¿Qué significa?

Estos resultados muestran que la esperanza de vida está relacionada con diferentes condiciones sociales, educativas y sanitarias.
La diferencia entre ambos grupos evidencia una desigualdad importante en las condiciones de vida. Asimismo, la relación observada con la escolaridad sugiere que la educación es un factor relevante al analizar el bienestar de las poblaciones.
Sin embargo, estas relaciones no demuestran por sí solas que un factor sea la causa directa de otro.

### 4. ¿Qué se recomendaría?

Se recomienda fortalecer las políticas públicas
orientadas a mejorar el acceso a los servicios de
salud, ampliar las oportunidades educativas y
reducir las desigualdades entre países.
También es importante prestar especial atención
a la mortalidad adulta y a las condiciones que
pueden afectar la calidad y duración de vida
de la población.
Finalmente, se recomienda continuar monitoreando
estos indicadores para identificar avances y
orientar decisiones basadas en información.
""")