# 🎓 TPI — Análisis de Datos · Grupo 1 · COM3

> **Tecnicatura Universitaria en Programación (UTN)**  
> Trabajo Práctico Integrador — Análisis de Datos sobre seguimiento académico de alumnos

---

## 👥 Integrantes

| Nombre | Rol |
|---|---|
| Ignacio Odorico | Integrante |
| Nahuel Aciar | Integrante |
| Celina Lopez | Integrante |
| Giuliano La Piana | Integrante |
| Facundo Rios | Integrante |

---

## 📋 Descripción del proyecto

Este proyecto analiza datos académicos de alumnos de la Tecnicatura en Programación (Comisión COM3) con el objetivo de identificar patrones de rendimiento, constancia y riesgo académico.

El trabajo fue desarrollado en etapas (**hitos**), cubriendo desde la exploración y limpieza de datos hasta la visualización interactiva con dashboards en tiempo real.

---

## 📁 Estructura del repositorio

```
📦 PROYECTO-Analisis-de-Datos
 ┣ 📓 TPI_Analisis_Datos_Grupo1.ipynb        ← Notebook principal con todo el análisis
 ┣ 📓 Template_TPI_Analisis_Datos.ipynb      ← Template base provisto por la cátedra
 ┣ 🐍 dashboard.py                           ← Dashboard interactivo (Streamlit)
 ┣ 📊 alumnos_utn.csv                        ← Dataset original
 ┣ 📊 datos_limpios.csv                      ← Dataset procesado y limpio
 ┣ 📁 Capturas Grafana-Hito3/               ← Capturas del dashboard en Grafana (Hito 3)
 ┗ 📁 capturas y video stremlet-Hito4/      ← Capturas y video del dashboard Streamlit (Hito 4)
```

---

## 🚀 Cómo ejecutar el dashboard (Hito 4 — Streamlit)

### Requisitos previos

Tener instalado Python 3.8 o superior. Luego instalar las dependencias:

```bash
pip install streamlit pandas matplotlib seaborn
```

### Pasos para correrlo

1. **Clonar el repositorio** (o descargar los archivos):
   ```bash
   git clone https://github.com/IgnacioOdorico/PROYECTO-Analisis-de-Datos.git
   cd PROYECTO-Analisis-de-Datos
   ```

2. **Asegurarse de que `datos_limpios.csv` esté en la misma carpeta** que `dashboard.py` ✅ (ya está incluido)

3. **Ejecutar el dashboard**:
   ```bash
   streamlit run dashboard.py
   ```

4. Se abrirá automáticamente en el navegador en `http://localhost:8501`

---

## 🎬 Video demostración — Hito 4 (Streamlit)

> El siguiente video muestra el dashboard funcionando con todos sus filtros y gráficos interactivos.

https://github.com/IgnacioOdorico/PROYECTO-Analisis-de-Datos/raw/main/capturas%20y%20video%20stremlet-Hito4/Video%20Hito4/Video%20Demostracion%20Hito%204%20(StreamLit).mp4

---

## 📸 Capturas — Hito 4 (Dashboard Streamlit)

### Vista general del dashboard

![Dashboard Streamlit - Vista 1](capturas%20y%20video%20stremlet-Hito4/img%20dashboard%201.png)

### Gráficos de análisis

![Dashboard Streamlit - Vista 2](capturas%20y%20video%20stremlet-Hito4/img%20dashboard%202.png)

### Tabla de detalle de alumnos

![Dashboard Streamlit - Vista 3](capturas%20y%20video%20stremlet-Hito4/img%20dashboard%203.png)

---

## 📊 Capturas — Hito 3 (Dashboard Grafana)

> Visualizaciones construidas con Grafana conectado a los datos procesados.

![Grafana - Captura 1](Capturas%20Grafana-Hito3/1.png)

![Grafana - Captura 2](Capturas%20Grafana-Hito3/2.png)

![Grafana - Captura 3](Capturas%20Grafana-Hito3/3.png)

![Grafana - Captura 4](Capturas%20Grafana-Hito3/4.png)

![Grafana - Captura 5](Capturas%20Grafana-Hito3/5.png)

### Vista desde Grafana (pantalla completa)

![Grafana - Vista completa 1](Capturas%20Grafana-Hito3/Vista%20desde%20grafana/vista%20desde%20grafana.png)

![Grafana - Vista completa 2](Capturas%20Grafana-Hito3/Vista%20desde%20grafana/vista%20desde%20grafana%202.png)

![Grafana - Vista completa 3](Capturas%20Grafana-Hito3/Vista%20desde%20grafana/vista%20desde%20grafana%203.png)

---

## 📈 ¿Qué muestra el dashboard?

El dashboard de Streamlit permite explorar los datos académicos con los siguientes **filtros interactivos**:

| Filtro | Descripción |
|---|---|
| 🏫 Comisión | Seleccionar una o múltiples comisiones |
| 🕐 Turno | Filtrar por turno (mañana / tarde / noche) |
| 🏙️ Ciudad | Filtrar por ciudad de residencia del alumno |
| 📌 Estado | Aprobado / Desaprobado / Libre |
| 🎂 Rango de edad | Slider para filtrar por edad |

### KPIs que muestra

- **Total de alumnos** según filtros aplicados
- **Promedio de Nota Final**
- **Tasa de aprobación** (%)
- **Alumnos en riesgo** (Índice de Constancia < 0.5)

### Gráficos incluidos

1. 📊 **Histograma** — Distribución de Notas Finales
2. 🌡️ **Heatmap** — Promedio por Comisión y Turno
3. 📦 **Boxplot** — Constancia en entrega de TPs vs. Nota del Parcial
4. 📊 **Barras apiladas** — Alumnos por Estado y Ciudad
5. 📋 **Tabla interactiva** — Detalle de todos los alumnos filtrados

---

## 🛠️ Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| 🐍 Python | Lenguaje principal |
| 📓 Jupyter Notebook | Exploración y análisis de datos |
| 🐼 Pandas | Procesamiento y limpieza de datos |
| 📊 Matplotlib / Seaborn | Visualizaciones estáticas |
| 🚀 Streamlit | Dashboard interactivo (Hito 4) |
| 📈 Grafana | Dashboard de monitoreo (Hito 3) |

---

<div align="center">
  <sub>TPI Análisis de Datos · Grupo 1 · COM3 · UTN</sub>
</div>
