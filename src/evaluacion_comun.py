"""evaluacion_comun.py · Regla de evaluación común (MetroPT-3, Grupo 3).

Fuente única de parámetros, fallos y zonas. Todos los cuadernos importan este
módulo; no se copian constantes ni fechas a mano.

Prioridad de zonas (la regla no la fija; propuesta): Excluido > Fallo >
Recuperación > Previa > Normal. Cada ciclo (o instante) pertenece a una sola zona.
"""
from pathlib import Path
import pandas as pd

# ------------------------------------------------------------------ parámetros
W_PRINCIPAL_D = 3              # días de zona Previa (principal)
W_SENSIBILIDAD_D = 7           # días de zona Previa (sensibilidad)
MARGEN_RECUPERACION_H = 24     # horas tras la reparación (F1: tras el fin del fallo)
UMBRAL_HUECO_H = 1             # hueco = salto > 1 h entre lecturas
UMBRAL_CONGELADO_H = 1         # congelado = TP3 y Oil_temperature sin cambio > 1 h
MARCHA_MIN = 1                 # minutos mínimos de marcha para un ciclo válido
CORRIENTE_MARCHA_A = 1.0       # Motor_current > 1 A = en marcha
FUSION_ALARMAS_H = 12          # sensibilidad: 6 y 24
COLA_CALIBRACION_D = 14        # sensibilidad: 7 y 21
CSV_SEP = ";"
CSV_DECIMAL = ","

ZONAS = ["Normal", "Previa", "Recuperación", "Fallo", "Excluido"]  # de menor a mayor prioridad
FALLOS_CSV = Path(__file__).with_name("fallos.csv")


# ---------------------------------------------------------------------- fallos
def leer_fallos(ruta=FALLOS_CSV) -> pd.DataFrame:
    """Lee fallos.csv y añade 'fin_recuperacion' (reparación + margen; F1: fin + margen)."""
    f = pd.read_csv(ruta, sep=CSV_SEP, parse_dates=["inicio", "fin", "reparacion"])
    base = f["reparacion"].fillna(f["fin"])
    f["fin_recuperacion"] = base + pd.Timedelta(hours=MARGEN_RECUPERACION_H)
    return f


def leer_intervalos(ruta) -> pd.DataFrame:
    """Lee un CSV con columnas desde;hasta (huecos o tramos congelados)."""
    return pd.read_csv(ruta, sep=CSV_SEP, usecols=["desde", "hasta"],
                       parse_dates=["desde", "hasta"])


def construir_excluidos(*tablas: pd.DataFrame) -> pd.DataFrame:
    """Une intervalos (huecos, congelados, ...) y fusiona los solapados."""
    t = pd.concat(tablas, ignore_index=True).sort_values("desde")
    salida = []
    for d, h in zip(t["desde"], t["hasta"]):
        if salida and d <= salida[-1][1]:
            salida[-1][1] = max(salida[-1][1], h)
        else:
            salida.append([d, h])
    return pd.DataFrame(salida, columns=["desde", "hasta"])


# ----------------------------------------------------------------------- zonas
def asignar_zona(tiempos, fallos: pd.DataFrame, excluidos: pd.DataFrame,
                 w_dias: float = W_PRINCIPAL_D) -> pd.Series:
    """Zona de cada marca de tiempo (p. ej. el inicio de cada ciclo).

    Se aplican de menor a mayor prioridad: Previa, Recuperación, Fallo, Excluido;
    lo no cubierto es Normal. Intervalos [inicio, fin) por la izquierda.
    """
    idx = pd.DatetimeIndex(tiempos)
    zona = pd.Series("Normal", index=idx, dtype="object")
    capas = [
        ("Previa", [(r.inicio - pd.Timedelta(days=w_dias), r.inicio) for r in fallos.itertuples()]),
        ("Recuperación", [(r.fin, r.fin_recuperacion) for r in fallos.itertuples()]),
        ("Fallo", [(r.inicio, r.fin) for r in fallos.itertuples()]),
        ("Excluido", list(zip(excluidos["desde"], excluidos["hasta"]))),
    ]
    for nombre, intervalos in capas:
        for d, h in intervalos:
            zona[(idx >= d) & (idx < h)] = nombre
    return zona.astype(pd.CategoricalDtype(ZONAS))


def bloques_normales(fallos: pd.DataFrame, inicio_datos, fin_datos,
                     w_dias: float = W_PRINCIPAL_D) -> pd.DataFrame:
    """Bloques de tiempo normal en calendario (sin descontar Excluido), en días."""
    inicio_datos, fin_datos = pd.Timestamp(inicio_datos), pd.Timestamp(fin_datos)
    bloques, desde = [], inicio_datos
    for r in fallos.sort_values("inicio").itertuples():
        hasta = r.inicio - pd.Timedelta(days=w_dias)
        if hasta > desde:
            bloques.append((desde, hasta))
        desde = max(desde, r.fin_recuperacion)
    if fin_datos > desde:
        bloques.append((desde, fin_datos))
    b = pd.DataFrame(bloques, columns=["desde", "hasta"])
    b["dias"] = ((b["hasta"] - b["desde"]).dt.total_seconds() / 86400).round(1)
    return b
