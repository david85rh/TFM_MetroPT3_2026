 # 📊 Resultados: 
Este directorio contiene los resultados y conclusiones de la ejecución de todos los cuadernos. Estos archivos son generados automáticamente tras la ejecución de todo el código fuente. Posteriormente estos ficheros se han agrupado en carpetas por `Cuaderno` y añadido un fichero `README` con las conclusines de cada una de las fases/cuaderno.
---
## 🗂️ Estructura del directorio

```text
Resultados/
├── Cuaderno 01/
|   ├── ...                                              # Archivos y figuras creada por carga, revisión de registros, huecos y calidad del dataset
|   └── README.md                                        # Conclusiones Cuaderno 01
├── Cuaderno 02/
|   ├── ...                                              # Archivos y figuras creada por Análisis de los 4 fallos, datos congelados y marcha continua
|   └── README.md                                        # Conclusiones Cuaderno 02
├── Cuaderno 03/
|   ├── ...                                              # Archivos y figuras creada por Extracción de ciclos, indicadores de fuga y regla común de evaluación
|   └── README.md                                        # Conclusiones Cuaderno 03
├── Cuaderno 04/
|   ├── figuras/
|   |   └── ...                                          # Figuras creada por Línea base, Isolation Forest y Autoencoder 
|   ├── tablas/
|   |   └── ...                                          # Tablas creada por Línea base, Isolation Forest y Autoencoder
|   ├── 04_registro_ejecucion.json                       # Registro de Ejecución creada por Línea base, Isolation Forest y Autoencoder 
|   └── README.md                                        # Conclusiones Cuaderno 04
├── Cuaderno 05/
|   ├── figuras/
|   |   └── ...                                          # Figuras creada por Indicador de Salud, Tiempo restante de vida útil(RUL)
|   ├── integracion/
|   |   └── ...                                          # Resultados de integración con el siguiente Cuaderno
|   ├── reproducibilidad/
|   |   └── ...                                          # Ficheros de trazabilidad de ejecución
|   ├── resultados_cientificos/
|   |   └── ...                                          # Resultados cientificos creados por Indicador de Salud, Tiempo restante de vida útil(RUL)
|   ├── tablas/
|   |   └── ...                                          # Tablas creada por Indicador de Salud, Tiempo restante de vida útil(RUL)
|   ├── validacion/
|   |   └── ...                                          # Resultados de Validación Indicador de Salud, Tiempo restante de vida útil(RUL)
|   └── README.md                                        # Conclusiones Cuaderno 05
├── Cuaderno 06/
|   ├── 06_OT_alarmas_reales_Autoencoder/
|   |   ├── ...                                          # Resultados Ejecución preliminar del `Cuaderno 06`
|   ├── 06_OT_alarmas_reales_Autoencoder_q99/
|   |   ├── ...                                          # Resultados ejecución final `Cuaderno 06`.Las 3 OT con alarmas reales que salen del `Cuaderno 06 v07` (son la entrada de la ronda 2).
|   ├── 06_OT_ejemplos/
|   |   ├── ...                                          # Las 4 OT de ejemplo del `Cuaderno 06`.
|   ├── ...                                              # Archivos y figuras creada por Catálogo AMFE, motor de reglas, OT con tabla de datos
|   └── README.md                                        # Conclusiones Cuaderno 06
├── Cuaderno 07/
|   ├── 07_OT_redactadas/
|   |   ├── ...                                          # Resultados ejecución preliminar `cuaderno 07`.
|   ├── 07_OT_redactadas_q99/
|   |   ├── ...                                          # Resultados ejecución final `cuaderno 07`. Los textos de Qwen3-4B y 1.7B, también los rechazados, los controles, la fluidez y las OT finales.
|   ├── OT-20200604-001.docx                             # Orden de Trabajo en formato *.docx creada por Redacción OT con PLN a partir de los apartados definidos.
|   └── README.md                                        # Conclusiones Cuaderno 07
└── README.md                                            # Descripción de contenido directorio Resultados
```
---
## 💡 Conclusiones: 

El prototipo modelo de mantenimiento prescriptivo de dos capas sobre el dataset público “MetroPT-3” diseñado demuestra la viabilidad técnica de encadenar tareas de aprendizaje automático como la detección de anomalías no supervisada, generación de indicador de salud y tiempo restante de vida útil, reglas AMFE y generación automática de órdenes de trabajo con revisión humana. Sin embargo, el sistema no está listo para operar de forma autónoma, ya que q99 detecta 3 de los 4 fallos a costa de generar 98 falsas alarmas. Mientras que el estimador RUL no llega a alcanzar coberturas P10-P90 adecuadas (49,3 % -->62,08 %).
La Capa 2 generó propuestas de OT con diagnóstico por reglas, prioridad y revisión humana; Qwen3-4B superó los controles en dos de las tres y el respaldo determinista cubrió la otra.

* <ins>Limitaciones:</ins>
  *	Datos sin etiquetas supervisadas de una unidad de producción de aire comprimido (APU) con solo cuatro fallos.
  *	Los huecos de datos y tramos congelados representan el 20,3 % del dataset.
  *	CIR-01 fue la única regla de evidencia A evaluable con los ciclos disponibles.
  *	Evaluación parcial del LLM (Qwen3-4B) y latencias de laboratorio (≈ 67 s/OT en GPU T4).
  *	Las tres OT recibieron prioridad P2, cuyo plazo de 72 h vencía después del inicio registrado de los fallos, con la banda por defecto de 1–7 días al no haber una estimación validada.

* <ins>Líneas de trabajo futuras:</ins>

  *	Validar los modelos y las reglas de diagnóstico con varias APU, fallos de distintas causas y los diagnósticos confirmados al cerrar las OT; recalibrar con ellos los plazos de la matriz de prioridad e integrar la estimación temporal de la Capa 1 cuando sea fiable.
  *	Desplegar arquitectura de ingesta en tiempo real y servidor GPU local, validación humana en GMAO.
