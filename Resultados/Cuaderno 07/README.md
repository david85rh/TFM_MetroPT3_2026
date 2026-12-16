# 💡 Conclusiones del cuaderno 07

Este cuaderno comprueba si un modelo de lenguaje abierto puede redactar la OT del cuaderno 06 conservando las cifras, fechas, códigos y palabras clave exigidos. Se probaron dos modelos, Qwen3-4B y Qwen3-1,7B, con las mismas instrucciones (`v1.0`) y los mismos controles, en dos rondas.

**Ronda 2 (final): 3 OT de la v05**

- Fidelidad: Qwen3-4B supera los controles en 2 de las 3 OT (F1 y F4). En F3 falla 3 controles. Qwen3-1,7B no supera ninguna (39 controles fallados), porque solo escribe los títulos de los apartados.
- Reproducibilidad: el 4B repite el mismo texto (chrF de 100).
- Coste: el 4B tarda 67 s por OT y usa 8,5 GB de GPU. El 1,7B tarda 8 s y usa 3,8 GB.
- Fluidez: 3,00 de media para el 4B y 4,00 para la OT determinista.
- OT finales: 2 las redacta el 4B y 1 (F3) sale de la OT determinista de respaldo. Ninguna OT sale con datos que no hayan pasado los controles.
- El plan B no se cumple: falla 1 de 3, menos de la mitad.

**Ronda 1 (preliminar): 4 OT de la v04.** El 4B superó los controles en 2 de 4 OT (F2 y F4). Fallaron F1 y F3, las dos con dos modos de fallo. El 1,7B no superó ninguna. El plan B no se cumplió: fallaron 2 de 4, justo la mitad. En fluidez salió al revés: 3,75 para el 4B y 2,50 para el determinista.

**Qué se puede decir.** Con estas instrucciones, el 4B superó los controles en 2 de las 4 OT de la ronda 1 y en 2 de las 3 de la ronda 2. Los controles detectaron los fallos, y el respaldo determinista evita que salga una OT que no haya pasado los controles. Los resultados de cada ronda se leen por separado: no se suman ni se comparan como una mejora. Pasar de 2 de 4 (50 %) a 2 de 3 (66,7 %) no demuestra que el modelo funcione mejor, porque las OT evaluadas son distintas. El 1,7B no sirve con estas instrucciones.

Fallaron justo las OT con varios modos de fallo (F1 y F3 en la ronda 1, F3 en la ronda 2). Es una observación de estos casos, no una conclusión estadística: son muy pocas OT y el F3 se repite.

En este trabajo, redactar la OT con un modelo de lenguaje no ha mejorado a la OT determinista. En fidelidad, la determinista es la referencia y el modelo, como mucho, la iguala. En fluidez, las dos rondas se contradicen y no permiten decir que uno de los dos métodos sea mejor.

**Límites**

- Son solo 3 OT (4 en la ronda 1). Con tan pocas, un solo fallo cambia mucho el porcentaje.
- La ronda 2 no es una prueba independiente: la OT del F3 está en las dos rondas, con el mismo contenido y otra alerta.
- La fluidez es una evaluación exploratoria: la puntúa una sola persona, a ciegas y de 1 a 5. La nota cambió de una ronda a otra, y en la ronda 2 el «a ciegas» pierde fuerza por la OT repetida. El formato de los textos permite intuir su origen, así que el «a ciegas» no es perfecto.
- Los controles no miden las causas probables, el efecto ni la evidencia. Las palabras clave se comparan por sus 5 primeras letras.
- Los controles comparan conjuntos de cifras, fechas, códigos y palabras clave. No garantizan la fidelidad del significado, ni que cada cifra esté en su campo.
- El control de seguridad exige el 100 % de las palabras clave, pero no garantiza que se conserven el significado, las negaciones ni el orden de las actuaciones.
- El respaldo determinista por OT sí está implementado. Es distinto del plan B, que no se activó.
- El cuaderno instala las últimas versiones de las librerías; las usadas están anotadas en el bloque 0. Eso no garantiza reproducir el resultado en el futuro, y la revisión exacta de cada modelo no quedó registrada.
- Si el cuaderno 05 (bandas de alarma) cambia las OT definitivas, habría que repetir la redacción, los controles, la decisión del plan B y la exportación, y revisar la fluidez si cambian los textos. Esto no se ha hecho.
- El 1,7B solo se probó con las instrucciones `v1.0`. No se puede decir que no sirva con otras.
- La reproducibilidad se comprobó en la misma sesión de Colab. Los tiempos varían de una ejecución a otra.
- Las instrucciones no se han ajustado para superar los controles de las OT finales, para no sobreajustarlas a ese conjunto.

**Línea de trabajo futura**

- Mejorar las instrucciones (`v1.1`) y probarlas con OT que no se hayan usado para ajustarlas.
- Pedir las notas de fluidez a un segundo evaluador, con una rúbrica.
- Ampliar los controles a las causas, el efecto y la evidencia.
- En una implantación industrial, mantener el apartado de seguridad determinista e inalterable.
- Recuperar la memoria de GPU de forma automática, en lugar de copiarla a mano a las tablas.
- Probar con más OT y con otros modelos, y volver a valorar el plan B.