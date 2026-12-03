## 🌍 Esperanza de vida: Salud y desarrollo global

### 📌 Descripción del proyecto

Este proyecto presenta un dashboard interactivo desarrollado en Python y Streamlit para explorar y analizar datos relacionados con la esperanza de vida, la escolaridad y la mortalidad adulta en diferentes países durante el periodo 2000–2015.

El dashboard permite visualizar patrones, comparar países desarrollados y países en desarrollo, aplicar filtros y consultar resultados estadísticos para facilitar la interpretación de los datos.

### Aplicación web

Puedes acceder al dashboard interactivo mediante el siguiente enlace:

https://life-expectancy-dashboard-ibg8hqy6o5ozswaciq6o2z.streamlit.app/

### Captura del dashboard
A continuación, se presenta una captura de la aplicación:
<img width="1357" height="604" alt="image" src="https://github.com/user-attachments/assets/7b059732-970a-463e-a2d4-afd341e82baa" />


### 🎯 Objetivos

* Analizar la evolución de la esperanza de vida a nivel mundial entre 2000 y 2015.
* Explorar la relación entre los años de escolaridad y la esperanza de vida.
* Comparar las condiciones de esperanza de vida entre países desarrollados y en desarrollo.
* Aplicar herramientas estadísticas para identificar diferencias significativas entre ambos grupos.
* Presentar los resultados mediante visualizaciones interactivas que faciliten la interpretación de los datos.
  
### 📊 Características del dashboard

La aplicación cuenta con las siguientes funcionalidades:

* **Filtros interactivos**: permiten seleccionar el estado de desarrollo, el periodo de análisis y los rangos de esperanza de vida.
* **Indicadores principales**: muestran la esperanza de vida promedio, la desviación estándar y la cantidad de registros analizados.
* **Gráfico de dispersión**: permite explorar la relación entre los años de escolaridad y la esperanza de vida.
* **Gráfico de líneas**: presenta la evolución de la esperanza de vida promedio a lo largo del tiempo, diferenciando los grupos de países.
* **Diagrama de cajas (Boxplot)**: permite comparar la distribución de la esperanza de vida según el estado de desarrollo.
* **Validación estadística**: utiliza la prueba t de Welch para evaluar si existen diferencias estadísticamente significativas entre los promedios de ambos grupos.
* **Hallazgos y conclusiones**: presenta la interpretación de los resultados y recomendaciones derivadas del análisis.

### Principales hallazgos

A partir del análisis realizado se identificaron los siguientes resultados:

1. **Diferencia en la esperanza de vida:** los países desarrollados registraron una esperanza de vida promedio de 79,20 años, mientras que los países en desarrollo presentaron un promedio de 67,11 años.

2. **Brecha entre grupos:** la diferencia entre los promedios de ambos grupos fue de aproximadamente 12,09 años.

3. **Relación entre escolaridad y esperanza de vida:** se obtuvo una correlación positiva de 0,78, lo que indica que los países con mayores niveles de escolaridad tienden a presentar una mayor esperanza de vida.

4. **Mortalidad adulta:** se encontró una correlación negativa de -0,70 entre la mortalidad adulta y la esperanza de vida, lo que evidencia que mayores niveles de mortalidad adulta tienden a relacionarse con una menor esperanza de vida.

5. **Validación estadística:** la prueba t de Welch obtuvo un estadístico de 47,8684 y un valor p inferior a 0,001, indicando una diferencia estadísticamente significativa entre los promedios de esperanza de vida de los dos grupos.

Los resultados numéricos corresponden a la configuración de filtros utilizada durante el análisis. La correlación entre escolaridad y esperanza de vida excluye los registros con escolaridad igual a cero, considerados valores no válidos para este cálculo. Los resultados pueden cambiar al modificar los filtros del dashboard.

### 🛠️ Tecnologías utilizadas
* Python
* Streamlit
* Pandas
* NumPy
* Matplotlib
* Seaborn
* SciPy
  
### 📁 Estructura del proyecto
life-expectancy-dashboard/ - app.py - Life Expectancy Data.csv - requirements.txt - README.md

### ▶️ Instalación y ejecución
**1. Clonar el repositorio:**
git clone https://github.com/luisasantosastroz/life-expectancy-dashboard.git

**2. Ingresar a la carpeta del proyecto:**
cd life-expectancy-dashboard

**3. Instalar las dependencias:**
pip install -r requirements.txt

**4. Ejecutar la aplicación:**
streamlit run app.py

### 📈 Análisis estadístico
El proyecto incorpora la prueba t de Welch para comparar la esperanza de vida promedio entre países 
desarrollados y países en desarrollo.
Se establece un nivel de significancia de 0.05 para determinar si las diferencias observadas entre 
ambos grupos son estadísticamente significativas.

### 👩‍💻 Estudiante
**Luisa Fernanda Santos Astroz**

