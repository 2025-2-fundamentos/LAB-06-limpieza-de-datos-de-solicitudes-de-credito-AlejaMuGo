"""
Escriba el codigo que ejecute la accion solicitada en la pregunta.
"""
import os
import pandas as pd


def pregunta_01():
    """
    Realice la limpieza del archivo "files/input/solicitudes_de_credito.csv".
    El archivo tiene problemas como registros duplicados y datos faltantes.
    Tenga en cuenta todas las verificaciones discutidas en clase para
    realizar la limpieza de los datos.

    El archivo limpio debe escribirse en "files/output/solicitudes_de_credito.csv"

    """
    source_path = "files/input/solicitudes_de_credito.csv"
    cleaned_path = "files/output/solicitudes_de_credito.csv"

    data = pd.read_csv(source_path, sep=";", index_col=0)

    # sexo
    data["sexo"] = data["sexo"].str.lower().str.strip()

    # tipo_de_emprendimiento
    data["tipo_de_emprendimiento"] = (
        data["tipo_de_emprendimiento"].str.lower().str.strip()
    )

    # idea_negocio
    idea_col = data["idea_negocio"].str.lower()
    idea_col = idea_col.str.replace("_", " ")
    idea_col = idea_col.str.replace("-", " ")
    idea_col = idea_col.str.strip()
    data["idea_negocio"] = idea_col

    # barrio
    barrio_col = data["barrio"].str.lower()
    barrio_col = barrio_col.str.replace("_", " ")
    barrio_col = barrio_col.str.replace("-", " ")
    data["barrio"] = barrio_col

    # estrato y comuna_ciudadano
    data["estrato"] = [int(valor) for valor in data["estrato"]]
    data["comuna_ciudadano"] = [int(valor) for valor in data["comuna_ciudadano"]]

    # fecha_de_beneficio con dos formatos
    beneficio_raw = data["fecha_de_beneficio"]
    beneficio_fmt1 = pd.to_datetime(beneficio_raw, format="%d/%m/%Y", errors="coerce")
    beneficio_fmt2 = pd.to_datetime(beneficio_raw, format="%Y/%m/%d", errors="coerce")
    data["fecha_de_beneficio"] = beneficio_fmt1.combine_first(beneficio_fmt2)

    # monto_del_credito
    monto_col = data["monto_del_credito"].astype(str)
    monto_col = monto_col.str.replace("$", "")
    monto_col = monto_col.str.replace(",", "")
    monto_col = monto_col.str.replace(".00", "")
    monto_col = monto_col.str.strip()
    data["monto_del_credito"] = monto_col

    # línea_credito
    linea_col = data["línea_credito"].str.lower().str.strip()
    linea_col = linea_col.str.replace("_", " ")
    linea_col = linea_col.str.replace("-", " ")
    linea_col = linea_col.str.strip()
    data["línea_credito"] = linea_col

    # eliminar duplicados y nulos
    data = data.drop_duplicates()
    data = data.dropna()

    os.makedirs(os.path.dirname(cleaned_path), exist_ok=True)
    data.to_csv(cleaned_path, sep=";", index=False)
