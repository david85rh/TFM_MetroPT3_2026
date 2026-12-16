# Integración del Cuaderno 05 con el Cuaderno 06

## Configuración experimental

- Modelo: Autoencoder.
- Política: q99.
- Ventana previa: 3 días.
- Cola de calibración: 14 días.
- Versión del adaptador: 1.0_experimental.
- Versión de interfaz: 1.0_experimental.
- Modo de generación: independiente.
- Versión Git registrada: d8887322df10cb01eb24f3be0c080d5e0956ade8.

## Dependencias

- Python
- pandas
- numpy
- pyarrow

## Archivos necesarios

- tablas/05_interfaz_cuaderno06.parquet
- integracion/adaptador_cuaderno05.py

## Ejemplo de utilización

La variable ruta_c05 debe apuntar a la carpeta
de resultados del Cuaderno 05 correspondiente
a la ejecución actual del proyecto.

    from pathlib import Path
    import sys

    ruta_c05 = Path(CARPETA_SALIDA_05).resolve()
    sys.path.insert(0, str(ruta_c05 / "integracion"))

    from adaptador_cuaderno05 import cargar_interfaz
    from adaptador_cuaderno05 import obtener_contexto_salud
    from adaptador_cuaderno05 import enriquecer_ot_con_salud

    interfaz05 = cargar_interfaz(
        ruta_c05 / "tablas" / "05_interfaz_cuaderno06.parquet"
    )

    contexto = obtener_contexto_salud(
        interfaz05,
        fallo_referencia,
        fecha_alarma
    )

## Enriquecimiento de una orden de trabajo

    ot_enriquecida = enriquecer_ot_con_salud(
        ot,
        interfaz05,
        fallo_referencia,
        fecha_alarma
    )

En una ejecución independiente del Cuaderno 06,
debe definirse ruta_c05 según la ubicación real
del paquete de resultados.

## Política de integración

El adaptador añade un bloque independiente denominado
contexto_salud_cuaderno05.

No modifica el diagnóstico, la prioridad, las acciones
ni el plazo de intervención originales.

Los valores ausentes se representan mediante None
en Python y null en JSON.

La recuperación requiere coincidencia temporal exacta.

No se permite enriquecer dos veces una misma OT.

La banda operativa del RUL permanece como No estimable.

No se autoriza la priorización automática mediante RUL
ni la reducción de la prioridad determinada por el AMFE.

## Estado de validación

- Compatibilidad C04-C05: True.
- Adaptador funcional: True.
- Pruebas sobre alarmas: True.
- Cortes temporales contrastados: True.
- Vinculación código-resultados: False.
- Integración con OT real: False.

## Limitaciones metodológicas

La integración tiene carácter retrospectivo.

El identificador fallo_referencia se utiliza para
reproducir experimentos históricos y no como predictor
de eventos futuros.

La disponibilidad teórica del modelo y su umbral
no garantiza una validación prospectiva integral.

El RUL experimental no constituye una predicción
validada para su utilización industrial.

La conservación de la prioridad original tampoco
demuestra que los plazos originales sean suficientes
para prevenir los fallos históricos.

El ejemplo de OT incluido en el paquete es simulado.

## Estado de la revisión metodológica

Conclusiones históricas aplicables al código fuente verificado
