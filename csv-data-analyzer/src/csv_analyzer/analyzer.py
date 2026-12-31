import pandas as pd
from pathlib import Path

def load_csv(file_path: str | Path) -> pd.DataFrame:
    """
    Carga un archivo CSV y devuelve su contenido como un DataFrame.
    Args:
        file_path: Ruta del archivo CSV que queremos cargar.
    Returns:
        Un DataFrame de Pandas con los datos del archivo.
    Raises:
        FileNotFoundError: Si el archivo indicado no existe.
    """

    # Convertimos la ruta recibida en un objeto Path
    file_path = Path(file_path)

    # Comprobamos que el archivo existe
    if not file_path.is_file():
        raise FileNotFoundError(
            f"No se ha encontrado el archivo: {file_path}"
        )
    
    # Leemos el archivo CSV utilizzando Pandas
    df = pd.read_csv(file_path)

    return df

def get_dataset_info(df: pd.DataFrame) -> dict:
    """
    Obtiene información general sobre un DataFrame.
    Args:
        df: DataFrame que queremos analizar.
    Returns:
        Un diccionario con información sobre el dataset.
    """

    # Comprobamos que el objetivo recibido sea un DataFrame
    if not isinstance(df, pd.DataFrame):
        raise TypeError("El objeto proporcionado debe ser un DataFrame.")
    
    # Obtenemos información general del dataset
    info = {
        "num_rows": df.shape[0],
        "num_columns": df.shape[1],
        "columns": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "missing_values": df.isnull().sum().to_dict(),
        "memory_usage": int(df.memory_usage(deep=True).sum())
    }

    return info

def analyze_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analiza los valores ausentes de cada columna del DataFrame.
    Args:
        df: DataFrame que queremos analizar.
    Returns:
        Un DataFrame con el número y porcentaje de valores ausentes.
    """

     # Comprobamos que el objeto recibido sea un DataFrame
    if not isinstance(df, pd.DataFrame):
        raise TypeError("El objeto proporcionado debe ser un DataFrame.")

    # Calculamos el número de valores ausentes por columna
    missing_count = df.isnull().sum()

    # Calculamos el porcentaje de valores ausentes por columna
    if len(df) == 0:
        missing_percentage = pd.Series(0.0, index=df.columns)
    else:
        missing_percentage = (missing_count / len(df)) * 100

    # Creamos un DataFrame con los resultados
    missing_info = pd.DataFrame({
        "missing_values": missing_count,
        "missing_percentage": missing_percentage
    })

    # Ordenamos las columnas según la cantidad de valores ausentes
    missing_info = missing_info.sort_values(
        by="missing_values",
        ascending=False
    )

    return missing_info

def analyze_duplicates(df: pd.DataFrame) -> dict:
    """
    Analiza los registros duplicados de un DataFrame.
    Args:
        df: DataFrame que queremos analizar.

    Returns:
        Un diccionario con información y filas duplicadas.
    """

    # Comprobamos que el objeto recibido sea un DataFrame
    if not isinstance(df, pd.DataFrame):
        raise TypeError("El objeto proporcionado debe ser un DataFrame.")

    # Identificamos las filas duplicadas
    duplicate_mask = df.duplicated()

    # Obtenemos las filas duplicadas
    duplicate_rows = df[duplicate_mask]

    # Contamos el número de registros duplicados
    duplicate_count = int(duplicate_mask.sum())

    # Calculamos el porcentaje de registros duplicados
    duplicate_percentage = (duplicate_count / len(df)) * 100 if len(df) > 0 else 0.0

    # Devolvemos los resultados en un diccionario
    return {
        "duplicate_count": duplicate_count,
        "duplicate_percentage": duplicate_percentage,
        "duplicate_rows": duplicate_rows
    }

def get_descriptive_statistics(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula estadísticas descriptivas de las columnas numéricas.
    Args:
        df: DataFrame que queremos analizar.

    Returns:
        Un DataFrame con las estadísticas descriptivas.
    """

    # Comprobamos que el objeto recibido sea un DataFrame
    if not isinstance(df, pd.DataFrame):
        raise TypeError("El objeto proporcionado debe ser un DataFrame.")

    # Seleccionamos únicamente las columnas numéricas
    numeric_df = df.select_dtypes(include="number")

    # Comprobamos que existan columnas numéricas
    if numeric_df.empty:
        return pd.DataFrame()

    # Calculamos las estadísticas descriptivas y redondeamos a dos decimales
    statistics = numeric_df.describe().round(2)

    return statistics