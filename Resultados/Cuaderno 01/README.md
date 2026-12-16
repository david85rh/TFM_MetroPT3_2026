# 💡 Conclusiones del cuaderno 01

![Disponibilidad](../01_disponibilidad_diaria.png)
<sub>🤖 *Imagen generada automaticamente con ejecución del `Cuaderno 01`.*</sub>

El dataset es el correcto y está completo en lo esencial: **1.516.948 lecturas** de 15 sensores, sin celdas vacías ni duplicados, con una lectura cada 10 s. Hay **160 huecos de más de 1 h** (868,5 h, el 17,0 % del periodo) que no se rellenan. Se concentran en pocos huecos largos (los 16 de más de 10 h suman el 40 % de las horas) y, en los de 1 a 6 h, el 80 % empieza entre las 19:00 y las 02:00. Antes de cada fallo falta entre el 4,6 % y el 29,9 % de los datos de los 3 días previos. Durante los fallos F1, F2 y F4 no falta ninguno, y en F3 falta el 7,5 %. La copia limpia del registro (`metropt3_limpio.parquet`) y la lista de huecos son la base de los cuadernos 02 y 03.

**Límites.** La causa de los huecos no se puede determinar con estos datos. La cobertura de los fallos solo cuenta huecos, no los tramos con señal congelada (cuaderno 02), y la antelación de alerta que se mida será un mínimo. La ventana de 7 d de F3 incluye el fallo F2, así que no es comparable con las demás.

**Siguiente paso.** El cuaderno 02 lee `metropt3_limpio.parquet` y `01_huecos_mayores_1h.csv`, y busca los tramos de datos congelados y explora los 4 fallos.
