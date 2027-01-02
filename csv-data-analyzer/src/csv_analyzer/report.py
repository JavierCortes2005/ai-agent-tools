import json
from pathlib import Path
import pandas as pd
from csv_analyzer.analyzer import (
    get_dataset_info,
    analyze_missing_values,
    analyze_duplicates,
    get_descriptive_statistics
)

def generate_report(df: pd.DataFrame) -> dict:
    """
    Genera un informe completo con los resultados del análisis del dataset.
    Args:
        df: DataFrame que queremos analizar.

    Returns:
        Un diccionario con los resultados de todos los análisis.
    """

    # Obtenemos información general del dataset
    dataset_info = get_dataset_info(df)

    # Analizamos los valores ausentes
    missing_values = analyze_missing_values(df)

    # Analizamos los registros duplicados
    duplicates = analyze_duplicates(df)

    # Calculamos las estadísticas descriptivas
    statistics = get_descriptive_statistics(df)

    # Convertimos los resultados de valores ausentes en un diccionario
    missing_values_dict = missing_values.to_dict(orient="index")

    # Convertimos las estadísticas descriptivas en un diccionario
    statistics_dict = statistics.to_dict(orient="index")

    # Creamos el informe con todos los resultados
    report = {
        "dataset_info": dataset_info,
        "missing_values": missing_values_dict,
        "duplicates": {
            "duplicate_count": duplicates["duplicate_count"],
            "duplicate_percentage": round(
                duplicates["duplicate_percentage"], 2
            )
        },
        "descriptive_statistics": statistics_dict
    }

    return report

def save_report(report: dict, output_path: str | Path) -> None:
    """
    Guarda un informe de análisis en formato JSON.
    Args:
        report: Diccionario con los resultados del análisis.
        output_path: Ruta donde queremos guardar el informe.
    """

    # Convertimos la ruta recibida en un objeto Path
    output_path = Path(output_path)

    # Creamos la carpeta de destino si no existe
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Guardamos el informe en formato JSON
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False,
            default=lambda value: (
                value.item() if hasattr(value, "item") else str(value)
            )
        )
