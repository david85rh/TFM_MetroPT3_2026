# Cuaderno 05 - TFM MetroPT3 2026

## Identificación

- Versión del cuaderno: v02.
- Versión del paquete: v02.
- Versión de interfaz: 1.0_experimental.
- Versión del adaptador: 1.0_experimental.
- Modo de ejecución: independiente.
- Versión Git de origen: d8887322df10cb01eb24f3be0c080d5e0956ade8.

## Objetivo

Caracterización del estado de salud del compresor,
estimación experimental del RUL e integración
con la capa prescriptiva.

## Estructura de resultados

- tablas: indicadores de salud e interfaz.
- integracion: adaptador Python y ejemplos JSON.
- validacion: evidencias de comprobación.
- resultados_cientificos: tablas para la memoria.
- figuras: imágenes PNG y SVG.
- reproducibilidad: entorno, configuración y trazabilidad.

## Configuración principal

- Modelo: Autoencoder.
- Política: q99.
- Ventana previa: 3 días.
- Cola de calibración: 14 días.
- Estimador k-NN: 15 vecinos.
- Horizonte experimental máximo: 72 horas.

## Resultados

- Registros HI: 39764.
- Registros interfaz C06: 20171.
- Predicciones experimentales RUL: 853.
- Predicciones LOFO: 472.
- Predicciones cronológicas: 381.
- Ciclos normales evaluados: 3323.
- Tablas científicas: 24.
- Indicadores principales: 29.
- Figuras científicas: 10.

## Validación técnica

- Comprobaciones totales: 110.
- Comprobaciones correctas: 107.
- Comprobaciones fallidas: 0.
- Validaciones pendientes: 3.
- Validación interna: 100.00 %.
- Integridad SHA256 inicial-final: verificada.
- Compatibilidad C04-C05: validada.
- Adaptador C05: validado funcionalmente.
- Exportaciones: verificadas.

## Integración

Consultar integracion/README_integracion.md.

El adaptador permite incorporar indicadores de salud
como información complementaria a las órdenes de trabajo.

Las pruebas realizadas no constituyen una validación
industrial en tiempo real.

## Restricciones operativas

- El RUL no está validado operativamente.
- La priorización automática mediante RUL está deshabilitada.
- No se autoriza reducir la prioridad determinada por el AMFE.
- La banda temporal operativa permanece como No estimable.

## Alcance metodológico

Los resultados tienen carácter retrospectivo y experimental.
La validación técnica interna no implica validación predictiva
prospectiva ni autorización para decisiones autónomas.

## Estado de validaciones externas

- Vinculación código-resultados: Pendiente de confirmación.
- Validación prospectiva integral: No demostrada.
- Integración con OT de C06: Pendiente de comprobación.
- Reproducibilidad desde entorno limpio: Confirmada.

## Reproducibilidad

Consultar los archivos de la carpeta reproducibilidad.
Se documentan las versiones de las dependencias,
la configuración experimental y las huellas SHA256
de los archivos de entrada.

## Integridad

El manifiesto SHA256 se encuentra en
validacion/05_manifest.json.

El manifiesto contiene las huellas de todos los archivos
del paquete, excepto la del propio manifiesto.

## Ejecución coordinada

La arquitectura contempla la ejecución independiente
y la ejecución coordinada mediante el Cuaderno 00.
La compatibilidad efectiva de la ejecución integrada
debe verificarse mediante una prueba conjunta.

El cierre del cuaderno no realiza descargas automáticas.
