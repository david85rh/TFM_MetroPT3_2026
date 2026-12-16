"""Adaptador de integración del Cuaderno 05.

TFM MetroPT3 2026.
Interfaz retrospectiva y experimental.
El RUL no está validado para priorización automática.
"""

import copy
import json
import numpy as np
import pandas as pd

VERSION_ADAPTADOR_05 = '1.0_experimental'
MODELO_INTERFAZ = 'Autoencoder'
POLITICA_INTERFAZ = 'q99'
VENTANA_INTERFAZ_D = 3
COLA_INTERFAZ_D = 14


def convertir_valor_json(valor):

    if valor is None or pd.isna(valor):
        return None

    if isinstance(valor, (pd.Timestamp, np.datetime64)):
        return pd.Timestamp(valor).isoformat()

    if isinstance(valor, (bool, np.bool_)):
        return bool(valor)

    if isinstance(valor, (int, np.integer)):
        return int(valor)

    if isinstance(valor, (float, np.floating)):

        if not np.isfinite(valor):
            return None

        return float(valor)

    return str(valor)


def preparar_interfaz_salud05(interfaz):

    resultado = interfaz.copy()

    columnas_requeridas = [
        "fallo_referencia",
        "indice_ciclo",
        "fecha",
        "modelo",
        "politica",
        "w_dias",
        "cola_dias",
        "health_index",
        "health_index_smoothed",
        "degradation_rate",
        "health_loss_24h",
        "alarma_q99",
        "puntuacion",
        "umbral",
        "HI_disponible",
        "HI_suavizado_disponible",
        "tasa_disponible",
        "perdida_24h_disponible",
        "modelo_q99_disponible_teoricamente",
        "alcance_validacion"
    ]

    assert resultado.columns.is_unique

    faltantes = sorted(
        set(columnas_requeridas)
        .difference(resultado.columns)
    )

    assert not faltantes, (
        f"Columnas ausentes en interfaz: {faltantes}"
    )

    resultado["fecha"] = pd.to_datetime(
        resultado["fecha"],
        errors="raise"
    )

    assert resultado[
        ["fallo_referencia", "fecha"]
    ].notna().all().all()

    assert not resultado.duplicated(
        ["fallo_referencia", "fecha"]
    ).any(), (
        "Existen coincidencias temporales duplicadas."
    )

    columnas_booleanas = [
        "alarma_q99",
        "HI_disponible",
        "HI_suavizado_disponible",
        "tasa_disponible",
        "perdida_24h_disponible",
        "modelo_q99_disponible_teoricamente"
    ]

    for columna in columnas_booleanas:

        assert resultado[columna].notna().all()

        assert pd.api.types.is_bool_dtype(
            resultado[columna]
        ), (
            f"Tipo booleano incorrecto en {columna}."
        )

    assert resultado["umbral"].gt(0).all()

    assert resultado["alcance_validacion"].notna().all()

    return resultado.set_index(
        ["fallo_referencia", "fecha"],
        drop=False
    ).sort_index()


def obtener_contexto_salud(
    interfaz,
    fallo_referencia,
    fecha_alarma
):

    fallo_referencia = int(fallo_referencia)

    fecha_alarma = pd.Timestamp(fecha_alarma)

    if pd.isna(fecha_alarma):

        raise ValueError(
            "La fecha de alarma no es válida."
        )

    assert isinstance(
        interfaz.index,
        pd.MultiIndex
    ), "La interfaz debe estar indexada."

    assert interfaz.index.names == [
        "fallo_referencia",
        "fecha"
    ]

    assert interfaz.index.is_unique

    clave = (
        fallo_referencia,
        fecha_alarma
    )

    # Recuperar el alcance de la propia interfaz,
    # sin depender de variables globales del notebook.

    alcances = (
        interfaz["alcance_validacion"]
        .dropna()
        .unique()
        .tolist()
    )

    alcance = (
        str(alcances[0])
        if len(alcances) == 1
        else "Evaluacion retrospectiva"
    )

    contexto_base = {
        "version_adaptador": VERSION_ADAPTADOR_05,
        "fuente": "Cuaderno 05",
        "alcance": alcance,
        "fallo_referencia": fallo_referencia,
        "fecha_solicitada": fecha_alarma.isoformat(),
        "informacion_disponible": False,
        "RUL_operativo_h": None,
        "banda_temporal_operativa": "No estimable",
        "banda_cuaderno06": None,
        "RUL_validado_operativamente": False,
        "permitir_priorizacion_automatica_RUL": False,
        "permitir_reducir_prioridad_AMFE": False
    }

    # Ausencia de coincidencia exacta

    if clave not in interfaz.index:

        contexto_base["estado"] = (
            "Sin coincidencia temporal exacta"
        )

        contexto_base["motivo"] = (
            "No existe información de salud "
            "para la referencia y fecha solicitadas."
        )

        return contexto_base

    fila = interfaz.loc[clave]

    assert isinstance(fila, pd.Series)

    # Comprobación temporal

    assert pd.Timestamp(
        fila["fecha"]
    ) == fecha_alarma

    contexto_base["alcance"] = (
        convertir_valor_json(
            fila["alcance_validacion"]
        )
    )

    # Disponibilidad teórica del modelo

    disponibilidad_modelo = fila[
        "modelo_q99_disponible_teoricamente"
    ]

    if (
        pd.isna(disponibilidad_modelo)
        or not bool(disponibilidad_modelo)
    ):

        contexto_base["estado"] = (
            "Modelo no disponible en el instante evaluado"
        )

        return contexto_base

    # Validación del umbral

    umbral = float(fila["umbral"])

    assert np.isfinite(umbral)
    assert umbral > 0

    # Advertencia metodológica según procedencia

    advertencia = (
        "Indicadores retrospectivos. "
        "No constituyen una validación prospectiva "
        "del estado futuro del equipo."
    )

    if "integrada" in str(
        contexto_base["alcance"]
    ).lower():

        advertencia += (
            " La revisión metodológica específica "
            "del código integrado está pendiente."
        )

    # 4. Construcción del contexto de salud

    contexto_base.update({
        "informacion_disponible": True,

        "estado": "Informacion recuperada",

        "indice_ciclo":
            convertir_valor_json(
                fila["indice_ciclo"]
            ),

        "fecha_observacion":
            convertir_valor_json(
                fila["fecha"]
            ),

        "configuracion": {
            "modelo": convertir_valor_json(
                fila["modelo"]
            ),
            "politica": convertir_valor_json(
                fila["politica"]
            ),
            "w_dias": convertir_valor_json(
                fila["w_dias"]
            ),
            "cola_dias": convertir_valor_json(
                fila["cola_dias"]
            )
        },

        "indicadores_salud": {
            "HI_instantaneo":
                convertir_valor_json(
                    fila["health_index"]
                ),

            "HI_suavizado":
                convertir_valor_json(
                    fila["health_index_smoothed"]
                ),

            "tasa_degradacion_HI_h":
                convertir_valor_json(
                    fila["degradation_rate"]
                ),

            "perdida_salud_24h":
                convertir_valor_json(
                    fila["health_loss_24h"]
                )
        },

        "informacion_anomalia": {
            "alarma_q99":
                convertir_valor_json(
                    fila["alarma_q99"]
                ),

            "puntuacion":
                convertir_valor_json(
                    fila["puntuacion"]
                ),

            "umbral_q99":
                convertir_valor_json(
                    fila["umbral"]
                ),

            "ratio_anomalia":
                convertir_valor_json(
                    fila["puntuacion"]
                    / fila["umbral"]
                )
        },

        "disponibilidad": {
            "HI_instantaneo":
                bool(fila["HI_disponible"]),

            "HI_suavizado":
                bool(fila["HI_suavizado_disponible"]),

            "tasa_degradacion":
                bool(fila["tasa_disponible"]),

            "perdida_salud_24h":
                bool(fila["perdida_24h_disponible"])
        },

        "estado_RUL": (
            "Experimental - No validado operativamente"
        ),

        "motivo_limitacion_RUL": (
            "Evidencia predictiva insuficiente"
        ),

        "advertencia_metodologica": advertencia
    })

    return contexto_base


def enriquecer_ot_con_salud(
    ot_original,
    interfaz,
    fallo_referencia,
    fecha_alarma
):

    assert isinstance(ot_original, dict), (
        "La orden de trabajo debe ser un diccionario."
    )

    ot_enriquecida = copy.deepcopy(
        ot_original
    )

    if "contexto_salud_cuaderno05" in ot_enriquecida:

        raise ValueError(
            "La OT ya contiene información "
            "del Cuaderno 05."
        )

    contexto = obtener_contexto_salud(
        interfaz,
        fallo_referencia,
        fecha_alarma
    )

    ot_enriquecida[
        "contexto_salud_cuaderno05"
    ] = contexto

    return ot_enriquecida




def cargar_interfaz(ruta_parquet):

    interfaz = pd.read_parquet(ruta_parquet)

    columnas_obligatorias = {
        "permitir_priorizacion_automatica_RUL",
        "permitir_reducir_prioridad_AMFE",
        "modelo_q99_disponible_teoricamente",
        "RUL_operativo_h",
        "banda_temporal_operativa",
        "banda_cuaderno06"
    }

    faltantes = columnas_obligatorias.difference(
        interfaz.columns
    )

    if faltantes:

        raise ValueError(
            f"Columnas ausentes: {faltantes}"
        )

    for columna in [
        "permitir_priorizacion_automatica_RUL",
        "permitir_reducir_prioridad_AMFE"
    ]:

        if not pd.api.types.is_bool_dtype(
            interfaz[columna]
        ):

            raise ValueError(
                f"Tipo booleano incorrecto: {columna}"
            )

        if interfaz[columna].isna().any():

            raise ValueError(
                f"Valores ausentes en política: {columna}"
            )

        if not interfaz[columna].eq(False).all():

            raise ValueError(
                f"Política incompatible: {columna}"
            )

    if interfaz["RUL_operativo_h"].notna().any():

        raise ValueError(
            "Existen estimaciones RUL operativas."
        )

    if interfaz["banda_cuaderno06"].notna().any():

        raise ValueError(
            "Existen bandas RUL no autorizadas."
        )

    if not interfaz[
        "banda_temporal_operativa"
    ].fillna("").eq("No estimable").all():

        raise ValueError(
            "Banda temporal operativa incompatible."
        )

    interfaz = preparar_interfaz_salud05(
        interfaz
    )

    if not interfaz[
        "modelo_q99_disponible_teoricamente"
    ].eq(True).all():

        raise ValueError(
            "Existen registros anteriores a calibración."
        )

    configuracion = (
        interfaz["modelo"].eq(MODELO_INTERFAZ)
        & interfaz["politica"].eq(POLITICA_INTERFAZ)
        & interfaz["w_dias"].eq(VENTANA_INTERFAZ_D)
        & interfaz["cola_dias"].eq(COLA_INTERFAZ_D)
    )

    if not configuracion.fillna(False).all():

        raise ValueError(
            "Configuración experimental incompatible."
        )

    return interfaz
