# Sistema de Mantenimiento Predictivo-Prescriptivo con Generación Automática de Órdenes de Trabajo (MetroPT-3)

Trabajo de Fin de Máster — **Máster de Formación Permanente en Inteligencia Artificial en Procesos Industriales y de Manufactura** (UNIR).

---

![Esquema](Imagenes/Esquema_TFM.jpg)
<sub>🤖 *Imagen generada por inteligencia artificial (Gemini).*</sub>

## 📋 Descripción del proyecto

Este repositorio contiene el desarrollo técnico y los cuadernos de experimentación de un **sistema de Inteligencia Artificial de dos capas** orientado al mantenimiento de unidades de producción de aire comprimido (*Air Production Units*, APU) de material rodante, evaluado *offline* sobre el caso de estudio **MetroPT-3** (compresor del metro de Oporto monitorizado entre febrero y agosto de 2020, con cuatro eventos de fallo por fuga de aire).

---

## 🎯 Objetivos del proyecto

1. **Detectar (Objetivo 1):** Identificar de forma no supervisada patrones anómalos precursores de fallo, evaluando evento a evento los 4 fallos (antelación frente al inicio de fuga y falsas alarmas por semana de operación normal), con umbrales causales fijados sin datos posteriores al evento y comparados contra una línea base simple.
2. **Estimar (Objetivo 2):** Construir un indicador de salud continuo y estimar de forma exploratoria el tiempo restante hasta el fallo (*Remaining Useful Life*, RUL) con intervalos de incertidumbre, validando con *leave-one-failure-out* y explicitando las limitaciones de contar con 4 fallos.
3. **Generar (Objetivo 3):** Generar automáticamente órdenes de trabajo (acción, prioridad, ventana de intervención y recursos) mediante reglas y optimización sobre costes supuestos, comparadas con un criterio simple de prioridad y derivando los casos dudosos a revisión humana.
4. **Valorar (Objetivo 4):** Estimar de forma simplificada el impacto operativo y económico frente al escenario sin sistema (paradas evitadas, indisponibilidad y coste esperado bajo hipótesis explícitas).

---

## 🏗️ Arquitectura funcional

```text
┌─────────────────────────────────────────────────────────────┐
│                  DataSet Público (MetroPT-3)                │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ CAPA PREDICTIVA (Objetivos 1 y 2)                           │
│ • Detección no supervisada de anomalías precursores         │
│ • Indicador de salud continuo (salida por bandas)           │
│ • Estimación exploratoria de RUL con intervalos de error    │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ CAPA PRESCRIPTIVA (Objetivo 3)                              │
│ • Catálogo de modos de fallo (AMFE) y reglas de diagnóstico │
│ • Generación y priorización de Órdenes de Trabajo (OT)      │
│ • Derivación a revisión humana ante incertidumbre alta      │
│ • Redacción técnica de la OT asistida por PLN               │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ VALORACIÓN DE IMPACTO (Objetivo 4)                          │
│ • Análisis simplificado con/sin sistema (paradas y costes)  │
└─────────────────────────────────────────────────────────────┘
```

---

## 🗂️ Estructura del repositorio

El flujo técnico está dividido en cuadernos secuenciales ejecutables en **Google Colab** acompañados de un cuaderno "orquestador" encargado de ejecutar el resto de cuadernos de forma secuencial en el orden correcto.(vinculados a la carpeta compartida `TFM_MetroPT3`):

```text
TFM_MetroPT3_2026/
├── Imagenes/
│   ├──...                                                  # Imágenes de Apoyo para redacción del fichero (readme.md)
├── metropt+3+dataset/
│   ├── Data Description_Metro.pdf                          # Descripción original del Dataset
|   └── Links_Descarga.md                                   # Enlace para poder descargar el dataset completo(UCI) y un dataset reducido(Kaggle)
|   src/
|   ├── 04_Resultados/
|   |   ├── 06_OT_alarmas_reales_Autoencoder/
|   |   |   └── ...                                         # Ordenes de Trabajo (OT) de los fallos reales usados por el Cuaderno_07
|   ├── Notebooks/
│   |   ├── Cuaderno_00_Orquestador_TFM_MetroPT3_v03.ipynb  # Orquestador, ejecución secuencial de todos los cuadernos
│   |   ├── Cuaderno_01_Carga_y_verificacion_v02.ipynb      # Carga, revisión de registros, huecos y calidad del dataset
│   |   ├── Cuaderno_02_Exploracion_fallos_v02.ipynb        # Análisis de los 4 fallos, datos congelados y marcha continua
│   |   ├── Cuaderno_03_Preparacion_de_datos_v02.ipynb      # Extracción de ciclos, indicadores de fuga y regla común de evaluación
│   |   ├── Cuaderno_04_Modelos_no_supervisados_v01.ipynb   # Línea base, Isolation Forest y Autoencoder 
|   |   ├── Cuaderno_05_Indicador_Salud_y_RUL_v02.ipynb     # Indicador de Salud, Tiempo restante de vida útil(RUL)
│   |   ├── Cuaderno_06_Capa2_Diagnostico_y_OT_v07.ipynb    # Catálogo AMFE, motor de reglas, OT con tabla de datos
|   |   ├──Cuaderno_07_Capa2_PLN_y_Redaccion_OT_v03.ipynb   # Redacción OT con PLN a partir de los apartados definidos.
│   ├── evaluacion_comun.py                                 # Funciones de evaluación utilizadas en todos los notebooks
|   ├── fallos.csv                                          # Listado de fallos y parámetros comunes
|   └── README.md                                           # Descripción de contenido e instrucciones
├── Resultados/
│   ├──...                                                  # Resultados y conclusiones de ejecución de cada cuaderno
└── README.md                                               # Descripción de contenido e instrucciones
```

---

## ⚙️ Metodología y reglas de evaluación

* **Sin fuga de datos futuros (*Data Leakage*):** Los modelos no supervisados se entrenan exclusivamente sobre tramos de operación normal y los umbrales de alarma se establecen de manera causal antes de evaluar cada evento de fallo.
* **Regla común de evaluación:** Todos los modelos comparten la misma definición de conjuntos de entrenamiento/prueba, zonas operativas, ventana $W$, cálculo de antelación y contabilización de falsas alarmas por semana de operación normal.
* **Validación en escasez de fallos:** Dado que el histórico contiene únicamente 4 eventos de fuga de aire, la estimación exploratoria de RUL se valida mediante *leave-one-failure-out* acompañando cada predicción con bandas de incertidumbre.

---

## 🔗 Stack tecnológico

* **Lenguaje:** Python 3.x
* **Entorno de desarrollo:** Google Colab & Google Drive (`TFM_MetroPT3`)
* **Análisis y Machine Learning:** `pandas`, `numpy`, `scikit-learn`, `scipy`
* **Deep Learning / PLN:** `PyTorch` / `TensorFlow`, `Qwen3` (Autoencoders), modelos de lenguaje para redacción estructurada de órdenes de trabajo
* **Visualización:** `matplotlib`, `seaborn`
* **Reproducilidad:** `IPython`, `nbformat`

---

## 🛠️ Instrucciones de Ejecución
01. Descarga el dataset completo (https://archive.ics.uci.edu/dataset/791/metropt+3+dataset)
02. Crear carpeta compartida `TFM_MetroPT3` en `Google Drive`
03. Copiar el dataset completo descargado `metropt+3+dataset.zip` en la carpeta creada anteriormente.
04. Copiar todos los ficheros del repositorio `src` en la carpeta creada anteriormente.
05. Verificar la estructura de fichero en `TFM_MetroPT3`.
```text
    TFM_MetroPT3/
    ├── 04_Resultados/
    |   |   ├── 06_OT_alarmas_reales_Autoencoder/
    |   |   |   └── ...                                         # 4 Ordenes de Trabajo (OT) de los 4 fallos reales usados por el Cuaderno_07
    |   ├── Notebooks/
    │   |   ├── Cuaderno_00_Orquestador_TFM_MetroPT3_v03.ipynb  # Orquestador, ejecución secuencial de todos los cuadernos
    │   |   ├── Cuaderno_01_Carga_y_verificacion_v02.ipynb      # Carga, revisión de registros, huecos y calidad del dataset
    │   |   ├── Cuaderno_02_Exploracion_fallos_v02.ipynb        # Análisis de los 4 fallos, datos congelados y marcha continua
    │   |   ├── Cuaderno_03_Preparacion_de_datos_v02.ipynb      # Extracción de ciclos, indicadores de fuga y regla común de evaluación
    │   |   ├── Cuaderno_04_Modelos_no_supervisados_v01.ipynb   # Línea base, Isolation Forest y Autoencoder 
    |   |   ├── Cuaderno_05_Indicador_Salud_y_RUL_v02.ipynb     # Indicador de Salud, Tiempo restante de vida útil(RUL)
    │   |   ├── Cuaderno_06_Capa2_Diagnostico_y_OT_v07.ipynb    # Catálogo AMFE, motor de reglas, OT con tabla de datos
    |   |   ├──Cuaderno_07_Capa2_PLN_y_Redaccion_OT_v03.ipynb   # Redacción OT con PLN a partir de los apartados definidos.
    │   ├── evaluacion_comun.py                                 # Funciones de evaluación utilizadas en todos los notebooks
    |   └── fallos.csv                                          # Listado de fallos y parámetros comunes
    |   └── metropt+3+dataset.zip                               # DataSet (Telemetría Febrero-->Agosto 2020)
```
06. Abrir el cuaderno orquestador `Cuaderno_00_Orquestador_TFM_MetroPT3_v02.ipynb` en `Google Colab`.  
   [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/david85rh/TFM_MetroPT3_2026/blob/main/src/Notebooks/Cuaderno_00_Orquestador_TFM_MetroPT3_v03.ipynb)
07. Seleccionar tipo de entorno de ejecución `GPU` necesario para el Cuaderno_07.![Entorno](Imagenes/Entorno_GPU.PNG)    
* Selección de entorno de ejecución:  
    * Pulsar sobre la opción desplegable ▼
    * Seleccionar `Cambiar tipo de entorno de ejecución`
    * Seleccionar un tipo de entorno GPU.(En nuestro caso `GPU T4` por utilizar cuentas gratuitas de google)![Select](Imagenes/Seleccion_GPU.PNG)  
    * Guardar la selección.
08. Ejecutar todas las celdas del Notebook.![Ejecutar](Imagenes/Ejecutar_Todas.PNG)  
    * Aceptar advertencia de ejecución de Código no creado por google
09. Otorga permisos de acceso a `Google Drive`. ![Permiso](Imagenes/Permiso_Conexion.PNG)
10. Durante la ejecución se mostraran los resultados de ejecución de cada celda de código de los cuadernos.
11. Esperar varios minutos
12. Al final la ejecución la `TFM_MetroPT3\04_Resultados` contendrá todos archivos y OTs creadas
13. `Google Colab` solicitará la descarga de los resultados del cuaderno 05 
   
---
 ## 📊 Resultados: 
La carpeta `Resultados` del repositorio contiene los resultados y conclusiones de la ejecución de cada uno de los cuadernos. Estos archivos son generados automáticamente tras la ejecución de todo el código fuente. Los ficheros y carpetas creadas por los cuadernos comienzan con una cabecera numérica que indican a que cuaderno/fase corresponden.
* 01_...: Ficheros resultado de la ejecución del `Cuaderno 01`
* 02_...: Ficheros resultado de la ejecución del `Cuaderno 02`
* 03_...: Ficheros resultado de la ejecución del `Cuaderno 03`
* Resultados cuaderno 04: Ficheros resultado de la ejecución del `Cuaderno 04`
*   └──`04_conclusiones_finales.md`: Conclusiones de la ejecución del `cuaderno 04`
* > **05_...: Ficheros resultado de la ejecución del `Cuaderno 05`(Pendiente)**
* 06_...: Ficheros resultado de la ejecución del `Cuaderno 06`
* 06_OT_alarmas_reales_Autoencoder: Resultados Ejecución preliminar del `Cuaderno 06`
* 06_OT_alarmas_reales_Autoencoder_q99: Resultados ejecución final `Cuaderno 06`.Las 3 OT con alarmas reales que salen del `Cuaderno 06 v07` (son la entrada de la ronda 2).
* 06_OT_ejemplos: Las 4 OT de ejemplo del `Cuaderno 06`.
* 07_OT_redactadas: Resultados ejecución preliminar `cuaderno 07`.
* 07_OT_redactadas_q99: Resultados ejecución final `cuaderno 07`. Los textos de Qwen3-4B y 1.7B, también los rechazados, los controles, la fluidez y las OT finales.

---

## 💡 Conclusiones: 

> **Pendiente Rellenar con Resumen de las conclusiones de la memória**

---

## 👥 Equipo y reparto de bloques

| Integrante | Responsabilidad principal |
| :--- | :--- |
| Ramírez Hernández, David | Contexto, objetivos SMART, estado del arte y repositorio |
| Aubry, Nicolas | Datos (`01`–`03`), regla común de evaluación, formato final y declaración de IA |
| Rodríguez Alonso, Alejandro | Detección de anomalías (`04`) y evaluación por evento |
| Martínez Ruiz, Iván | Indicador de salud y RUL (`05`), conclusiones y resumen ejecutivo |
| Paredes Parra, Salvador | Órdenes de trabajo, PLN y análisis de costes (`06`-`07`) |

---

## 📄 Licencia y uso académico

Proyecto desarrollado con fines estrictamente académicos en el marco del Trabajo de Fin de Máster (UNIR). El conjunto de datos **MetroPT-3** pertenece a sus respectivos autores y se utiliza bajo sus condiciones de acceso público para investigación.
