"""Lectura, limpieza y codificacion de los datos de socios.

Las mismas funciones se usan al ENTRENAR (sobre el CSV) y al PREDECIR (sobre
una fila que llega a la API): asi el modelo siempre recibe los datos
preparados de la misma forma.
"""

import pandas as pd

OBJETIVO = "baja"
COLUMNAS_OBLIGATORIAS = [
    "edad",
    "meses_antiguedad",
    "visitas_mes",
    "plan",
    "cuota_mensual",
    "entrenador_personal",
    "quejas_ultimo_anio",
    OBJETIVO,
]
COLUMNAS_CON_NULOS = ["visitas_mes", "cuota_mensual"]
PLANES = {"basico": 0, "estandar": 1, "premium": 2}
SI_NO = {"no": 0, "si": 1}
# Orden exacto de columnas que recibe el modelo
VARIABLES = [
    "edad",
    "meses_antiguedad",
    "visitas_mes",
    "plan",
    "cuota_mensual",
    "entrenador_personal",
    "quejas_ultimo_anio",
]


def cargar_datos(ruta) -> pd.DataFrame:
    datos = pd.read_csv(ruta)
    for c in COLUMNAS_OBLIGATORIAS:
        if c not in datos.columns:
            raise ValueError(f"Falta la columna {c}")
    return datos


def normalizar_texto(valor) -> str:
    return valor.lower().strip()


def limpiar(datos: pd.DataFrame) -> pd.DataFrame:
    copia = datos.copy()
    copia.dropna(subset=[OBJETIVO], inplace=True)
    for c in COLUMNAS_CON_NULOS:
        copia[c] = copia[c].fillna(copia[c].median())
    copia["plan"] = copia["plan"].apply(normalizar_texto)
    copia["entrenador_personal"] = copia["entrenador_personal"].apply(normalizar_texto)
    return copia


def codificar(datos: pd.DataFrame) -> pd.DataFrame:
    codificado = datos.copy()
    codificado["plan"] = codificado["plan"].replace(PLANES).astype(int)
    codificado["entrenador_personal"] = (
        codificado["entrenador_personal"].replace(SI_NO).astype(int)
    )
    return codificado[VARIABLES]
