# 💡Conclusiones del cuaderno 02

![Disponibilidad](02_episodios_marcha_continua.png)
<sub>🤖 *Imagen generada automaticamente con ejecución del `Cuaderno 02`.*</sub>

En los 4 fallos el compresor deja de parar y la presión no llega a la de parada. Los síntomas previos son episodios de marcha continua que aparecen entre ≈ 2 y ≈ 7 días antes, pero también hay episodios parecidos en periodos Normales, así que por sí solos no bastan para detectar un fallo.

![Fallo:01](02_fallo_1.png)
<sub>🤖 *Imagen generada automaticamente con ejecución del `Cuaderno 02`(Gráfica Fallo 1).*</sub>

1. **Firma del fallo:** en los 4 fallos el compresor pasa a marcha continua sin alcanzar la presión de parada (≈ 10 bar). En los fallos 1–3 la presión se mantiene en ≈ 8–9 bar con la corriente en ≈ 5,5 A; en el fallo 4 cae hasta ≈ 6 bar.
2. **Síntomas previos:** episodios de marcha continua en la Previa (F1: 12/04 y 13/04, a 5,5 y 4,2 días; F2: 23/05, a 6,6 días; F3: 01/06 y 03/06, a 3,8 y 2,0 días; F4: 08/07, a ≈ 6,8 días) y, en el F4, marcha continua desde 14,6 h antes. Salvo el del 12/04 (11,9 h) y el del F4, duran menos de 2 h.
3. **Calidad de datos:** huecos y congelados suman 1.037,6 h, el 20 % de las 5.116 h del periodo: 868,5 h de huecos (01) y 7 tramos congelados (169,1 h). Antes de los fallos 1 y 2 hay congelados de ≈ 15 y ≈ 42 h; antes del 3 y del 4 no hay. El F4 es el fallo con más huecos (29,9 % de sus 3 días previos, cuaderno 01).
4. **Indicador no específico:** hay 4 episodios Normales de más de 10 h (12/03, 28/03, 13/05 y 19/05; de 11,2 a 21,5 h), del mismo orden que los de los fallos (1,6 a 30,1 h). La duración no separa fallos de Normales: hay que combinar la marcha continua con otros indicadores físicos (Capa 1).
5. **Ventana W:** los episodios de la Previa aparecen entre ≈ 2 y ≈ 7 días antes del fallo y, en el F4, desde 14,6 h antes. La regla común (aprobada el 1/11) fija **W = 3 días como principal y 7 días como sensibilidad**. Con W = 3 días solo F3 y F4 tendrían un episodio previo; F1 y F2 exigen W ≥ 4,2 y 6,6 días. Para el F3 el máximo posible es ≈ 4,9 días.
6. **Sensores redundantes:** COMP, MPG y DV_eletric son una sola señal (MPG igual a COMP en el 99,99 % de las lecturas; DV_eletric, su inversa), y TP3 y Reservoirs miden casi lo mismo (el 03 usa solo Reservoirs). Se pueden quitar MPG, DV_eletric y uno de TP3/Reservoirs sin perder información. TP2 y H1 siguen esa señal sin ser copias. Pressure_switch, Oil_level y Caudal_impulses apenas se relacionan con el resto.

![Mapa Calor](02_mapa_calor_sensores.png)
<sub>🤖 *Imagen generada automaticamente con ejecución del `Cuaderno 02`.*</sub>

**Límites.** La fecha de reparación del fallo 1 no está confirmada y la del 2 es provisional (por verificar); las del 3 y el 4 son las de la UCI. No se sabe si los episodios Normales con firma de fallo (12/03, 28/03, 13/05, 19/05) son eventos que la tabla UCI no recoge: hay que consultarlo con Ricardo. Los datos congelados se detectan solo con TP3 y la temperatura del aceite. La correlación mide la redundancia entre sensores, no su utilidad para detectar fugas.

**Siguiente paso.** El cuaderno 03 lee `metropt3_limpio.parquet`, `01_huecos_mayores_1h.csv`, `02_tramos_congelados.csv` y `02_episodios_marcha_continua.csv` para excluir huecos y congelados, construir los ciclos del compresor y calcular sus indicadores.
