## 🌍 Esperanza de vida: Salud y desarrollo global

### 📌 Descripción del proyecto

Este proyecto consiste en el desarrollo de un dashboard interactivo utilizando Python y Streamlit, cuyo 
propósito es analizar la esperanza de vida a nivel mundial y su relación con diferentes indicadores de 
salud, educación y desarrollo económico.

El análisis comprende el periodo 2000-2015 y permite identificar diferencias entre países desarrollados 
y países en desarrollo, así como explorar los factores asociados con la esperanza de vida de las poblaciones.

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

