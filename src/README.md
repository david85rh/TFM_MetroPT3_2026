# 💻 Código Fuente
 Este directorio contiene todo el código fuente desarrallo para el trabajo de Fin de Máster.  
 El flujo técnico está dividido en cuadernos secuenciales ejecutables en **Google Colab** acompañados de un cuaderno "orquestador" encargado de ejecutar el resto de cuadernos de forma secuencial en el orden correcto.(vinculados a la carpeta compartida `TFM_MetroPT3`):
 ---
 ## 🗂️ Estructura del directorio

```text
src/
├── 04_Resultados/
|   ├── 06_OT_alarmas_reales_Autoencoder/
|   └── ...                                              # Ordenes de Trabajo (OT) de los fallos reales usados por el Cuaderno_07
├── Notebooks/
|   ├── Cuaderno_00_Orquestador_TFM_MetroPT3_v03.ipynb   # Orquestador, ejecución secuencial de todos los cuadernos
|   ├── Cuaderno_01_Carga_y_verificacion_v02.ipynb       # Carga, revisión de registros, huecos y calidad del dataset
|   ├── Cuaderno_02_Exploracion_fallos_v02.ipynb         # Análisis de los 4 fallos, datos congelados y marcha continua
|   ├── Cuaderno_03_Preparacion_de_datos_v02.ipynb       # Extracción de ciclos, indicadores de fuga y regla común de evaluación
|   ├── Cuaderno_04_Modelos_no_supervisados_v01.ipynb    # Línea base, Isolation Forest y Autoencoder 
|   ├── Cuaderno_05_Indicador_Salud_y_RUL_v02.ipynb      # Indicador de Salud, Tiempo restante de vida útil(RUL)
|   ├── Cuaderno_05.ipynb                                # Índice de salud, RUL con incertidumbre y leave-one-failure-out 
|   ├── Cuaderno_06_Capa2_Diagnostico_y_OT_v07.ipynb     # Catálogo AMFE, motor de reglas, OT con tabla de datos
|   ├──Cuaderno_07_Capa2_PLN_y_Redaccion_OT_v03.ipynb    # Redacción OT con PLN a partir de los apartados definidos.
├── evaluacion_comun.py                                  # Funciones de evaluación utilizadas en todos los notebooks
├── fallos.csv                                           # Listado de fallos y parámetros comunes
└── README.md                                            # Descripción de contenido e instrucciones
```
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
    │   |   ├── Cuaderno_00_Orquestador_TFM_MetroPT3_v03.ipynb     # Orquestador, ejecución secuencial de todos los cuadernos
    │   |   ├── Cuaderno_01_Carga_y_verificacion_v02.ipynb      # Carga, revisión de registros, huecos y calidad del dataset
    │   |   ├── Cuaderno_02_Exploracion_fallos_v02.ipynb        # Análisis de los 4 fallos, datos congelados y marcha continua
    │   |   ├── Cuaderno_03_Preparacion_de_datos_v02.ipynb      # Extracción de ciclos, indicadores de fuga y regla común de evaluación
    │   |   ├── Cuaderno_04_Modelos_no_supervisados_v01.ipynb   # Línea base, Isolation Forest y Autoencoder 
    |   |   ├── Cuaderno_05_Indicador_Salud_y_RUL_v02.ipynb      # Indicador de Salud, Tiempo restante de vida útil(RUL)
    │   |   ├── Cuaderno_06_Capa2_Diagnostico_y_OT_v07.ipynb    # Catálogo AMFE, motor de reglas, OT con tabla de datos
    |   |   ├──Cuaderno_07_Capa2_PLN_y_Redaccion_OT_v03.ipynb   # Redacción OT con PLN a partir de los apartados definidos.
    │   ├── evaluacion_comun.py                                 # Funciones de evaluación utilizadas en todos los notebooks
    |   └── fallos.csv                                          # Listado de fallos y parámetros comunes
    |   └── metropt+3+dataset.zip                               # DataSet (Telemetría Febrero-->Agosto 2020)
```
06. Abrir el cuaderno orquestador `Cuaderno_00_Orquestador_TFM_MetroPT3_v02.ipynb` en `Google Colab`.  
   [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/david85rh/TFM_MetroPT3_2026/blob/main/src/Notebooks/Cuaderno_00_Orquestador_TFM_MetroPT3_v03.ipynb)
07. Seleccionar tipo de entorno de ejecución `GPU` necesario para el Cuaderno_07.![Entorno](../Imagenes/Entorno_GPU.PNG)    
* Selección de entorno de ejecución:  
    * Pulsar sobre la opción desplegable ▼
    * Seleccionar `Cambiar tipo de entorno de ejecución`
    * Seleccionar un tipo de entorno GPU.(En nuestro caso `GPU T4` por utilizar cuentas gratuitas de google)![Select](../Imagenes/Seleccion_GPU.PNG)  
    * Guardar la selección.
08. Ejecutar todas las celdas del Notebook.![Ejecutar](../Imagenes/Ejecutar_Todas.PNG)  
    * Aceptar advertencia de ejecución de Código no creado por google
09. Otorga permisos de acceso a `Google Drive`. ![Permiso](../Imagenes/Permiso_Conexion.PNG)
10. Durante la ejecución se mostraran los resultados de ejecución de cada celda de código de los cuadernos.
11. Esperar varios minutos
12. Al final la ejecución la `TFM_MetroPT3\04_Resultados` contendrá todos archivos y OTs creadas
13. `Google Colab` solicitará la descarga de los resultados del `Cuaderno 05`. 
