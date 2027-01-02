import json
import pandas as pd
import pytest
from csv_analyzer.report import generate_report, save_report

def test_generate_report():
    # Creamos un DataFrame de prueba
    df = pd.DataFrame({
        "nombre": ["Ana", "Carlos", "Ana"],
        "edad": [25, 32, 25],
        "salario": [25000, 32000, 25000]
    })

    # Generamos el informe
    report = generate_report(df)

    # Comprobamos la estructura general del informe
    assert isinstance(report, dict)
    assert "dataset_info" in report
    assert "missing_values" in report
    assert "duplicates" in report
    assert "descriptive_statistics" in report

    # Comprobamos la información general
    assert report["dataset_info"]["num_rows"] == 3
    assert report["dataset_info"]["num_columns"] == 3

    # Comprobamos los duplicados
    assert report["duplicates"]["duplicate_count"] == 1
    assert report["duplicates"]["duplicate_percentage"] == 33.33

def test_generate_report_invalid_input():
    # Comprobamos que se produzca un error al recibir un objeto incorrecto
    with pytest.raises(TypeError):
        generate_report("datos incorrectos")

def test_save_report(tmp_path):
    # Creamos un informe de prueba
    report = {
        "dataset_info": {
            "num_rows": 3,
            "num_columns": 2
        }
    }

    # Definimos la ruta del archivo de salida
    output_path = tmp_path / "reports" / "test_report.json"

    # Guardamos el informe
    save_report(report, output_path)

    # Comprobamos que el archivo se haya creado
    assert output_path.exists()

    # Leemos el archivo JSON generado
    with output_path.open("r", encoding="utf-8") as file:
        saved_report = json.load(file)

    # Comprobamos que el contenido sea correcto
    assert saved_report == report

def test_generate_report_empty_dataframe():
    # Creamos un DataFrame vacío con dos columnas
    df = pd.DataFrame(columns=["edad", "salario"])

    # Generamos el informe
    report = generate_report(df)

    # Comprobamos la información general
    assert report["dataset_info"]["num_rows"] == 0
    assert report["dataset_info"]["num_columns"] == 2

    # Comprobamos que no existan duplicados
    assert report["duplicates"]["duplicate_count"] == 0
    assert report["duplicates"]["duplicate_percentage"] == 0.0

    # Comprobamos que no se generen estadísticas numéricas
    assert report["descriptive_statistics"] == {}

def test_generate_report_no_numeric_columns():
    # Creamos un DataFrame sin columnas numéricas
    df = pd.DataFrame({
        "nombre": ["Ana", "Carlos"],
        "ciudad": ["Madrid", "Barcelona"]
    })

    # Generamos el informe
    report = generate_report(df)

    # Comprobamos que la información general sea correcta
    assert report["dataset_info"]["num_rows"] == 2
    assert report["dataset_info"]["num_columns"] == 2

    # Comprobamos que no existan estadísticas numéricas
    assert report["descriptive_statistics"] == {}

def test_save_report_creates_directory(tmp_path):
    # Creamos un informe de prueba
    report = {
        "dataset_info": {
            "num_rows": 5,
            "num_columns": 3
        }
    }

    # Definimos una ruta dentro de una carpeta inexistente
    output_path = tmp_path / "new_folder" / "report.json"

    # Comprobamos que la carpeta todavía no existe
    assert not output_path.parent.exists()

    # Guardamos el informe
    save_report(report, output_path)

    # Comprobamos que se haya creado la carpeta y el archivo
    assert output_path.parent.exists()
    assert output_path.exists()