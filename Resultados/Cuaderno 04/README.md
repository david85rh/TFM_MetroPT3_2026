# 💡 Conclusiones Cuaderno 04

## Resultados principales

Configuración: **W3, cola de 14 días de calendario y fusión de 12 h**. 

| Modelo | Política | Fallos detectados | Antelación mediana (h) | Falsas alarmas/semana: mediana [mín.–máx.] | Máximo tiempo Normal en alarma (%) |
|---|---|---:|---:|---|---:|
| Baseline | Operativa | 1/4 | 46,49 | 0,172 [0,000–0,771] | 0,370 |
| Baseline | q99 | 3/4 | 54,18 | 2,219 [1,054–4,281] | 1,990 |
| Isolation Forest | Operativa | 0/4 | — | 0,000 [0,000–0,385] | 0,076 |
| Isolation Forest | q99 | 3/4 | 55,47 | 1,668 [0,819–5,022] | 2,781 |
| Autoencoder | Operativa | 1/4 | 46,49 | 0,155 [0,000–0,227] | 0,090 |
| Autoencoder | q99 | 3/4 | 54,18 | 2,530 [1,405–4,446] | 2,018 |

![Puntuación](figuras/04_B8_puntuaciones_umbrales_alrededor_fallos_W3.pngg)
<sub>🤖 *Imagen generada automáticamente con ejecución del `Cuaderno 04`(Evolución Temporal Fallo 1.*</sub> 

La antelación se calcula únicamente sobre los fallos detectados. Las medianas y rangos describen ajustes con periodos solapados, no una tasa global ni intervalos de confianza.

## Sensibilidad a la ventana Previa

| Modelo | Política | Detecciones W3 | Detecciones W7 |
|---|---|---:|---:|
| Baseline | Operativa | 1/4 | 3/4 |
| Baseline | q99 | 3/4 | 4/4 |
| Isolation Forest | Operativa | 0/4 | 2/4 |
| Isolation Forest | q99 | 3/4 | 4/4 |
| Autoencoder | Operativa | 1/4 | 3/4 |
| Autoencoder | q99 | 3/4 | 4/4 |

W7 modifica la ventana, el entrenamiento y la calibración. También aumenta las oportunidades de coincidencia entre alarmas y fallos; una mayor cobertura no demuestra por sí sola una mejora predictiva.

## Interpretación y decisión pendiente

- La política operativa busca una frecuencia aproximada en calibración, pero no garantiza un máximo semanal en evaluación.
- q99 es una referencia complementaria: no impone el objetivo semanal.
- La comparación debe considerar conjuntamente detección, antelación, falsas alarmas y horas en alarma.
- Se mantiene la configuración principal acordada. Las sensibilidades no se utilizan para elegir retrospectivamente la mejor combinación.
- No se establece un ganador definitivo. La elección futura requiere costes de fallos omitidos, capacidad de inspección y validación con nuevos datos.

## Limitaciones

- Solo se dispone de cuatro fallos registrados.
- Normal significa ausencia de fallo anotado según la regla, no certificación de funcionamiento sano.
- La calibración tiene poca exposición y puede estar condicionada por episodios extremos.
- El detector actualiza su puntuación al completar un ciclo; puede no observar a tiempo episodios prolongados de marcha.
- Se ha utilizado una semilla por modelo aleatorio; no se ha evaluado la variabilidad entre semillas.
- El protocolo se revisó durante el desarrollo tras observar resultados. El análisis sigue siendo exploratorio, no una validación independiente.
- No se ha demostrado que las detecciones superen una referencia de coincidencia aleatoria.
