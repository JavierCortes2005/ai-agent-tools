import pandas as pd
import pytest
from csv_analyzer.analyzer import (
    load_csv,
    get_dataset_info,
    analyze_missing_values,
    analyze_duplicates,
    get_descriptive_statistics
)

def test_load_csv():
    # Cargamos el archivo CSV de ejemplo
    df = load_csv("csv-data-analyzer/examples/sample_data.csv")

    # Comprobamos que el resultado sea un DataFrame
    assert isinstance(df, pd.DataFrame)

    # Comprobamos que el archivo contiene 6 filas
    assert len(df) == 6

    # Comprobamos que contiene las columnas esperadas
    assert list(df.columns) == ["nombre", "edad", "ciudad", "salario"]

def test_load_csv_file_not_found():
    # Comprobamos que se produzca un error si el archivo no existe
    with pytest.raises(FileNotFoundError):
        load_csv("archivo_inexistente.csv")

def test_load_csv_data():
    # Cargamos el archivo CSV de ejemplo
    df = load_csv("csv-data-analyzer/examples/sample_data.csv")

    # Comprobamos que el primer registro contiene los datos esperados
    assert df.iloc[0]["nombre"] == "Ana"
    assert df.iloc[0]["edad"] == 25
    assert df.iloc[0]["ciudad"] == "Madrid"
    assert df.iloc[0]["salario"] == 25000

def test_get_dataset_info():
    # Cargamos el archivo CSV de ejemplo
    df = load_csv("csv-data-analyzer/examples/sample_data.csv")

    # Obtenemos la información general del dataset
    info = get_dataset_info(df)

    # Comprobamos que el resultado sea un diccionario
    assert isinstance(info, dict)

    # Comprobamos el número de filas y columnas
    assert info["num_rows"] == 6
    assert info["num_columns"] == 4

    # Comprobamos los nombres de las columnas
    assert info["columns"] == ["nombre", "edad", "ciudad", "salario"]

    # Comprobamos que no existen valores ausentes
    assert info["missing_values"] == {
        "nombre": 0,
        "edad": 0,
        "ciudad": 0,
        "salario": 0
    }

    # Comprobamos que el uso de memoria sea un entero
    assert isinstance(info["memory_usage"], int)

def test_get_dataset_info_invalid_input():
    # Comprobamos que se produzca un error si no proporcionamos un DataFrame
    with pytest.raises(TypeError):
        get_dataset_info("esto no es un DataFrame")

def test_analyze_missing_values():
    # Creamos un DataFrame con algunos valores ausentes
    df = pd.DataFrame({
        "nombre": ["Ana", "Carlos", None, "Pedro"],
        "edad": [25, None, 30, None],
        "ciudad": ["Madrid", "Barcelona", "Valencia", "Sevilla"]
    })

    # Analizamos los valores ausentes
    result = analyze_missing_values(df)

    # Comprobamos que el resultado sea un DataFrame
    assert isinstance(result, pd.DataFrame)

    # Comprobamos el número de valores ausentes
    assert result.loc["edad", "missing_values"] == 2
    assert result.loc["nombre", "missing_values"] == 1
    assert result.loc["ciudad", "missing_values"] == 0

    # Comprobamos los porcentajes de valores ausentes
    assert result.loc["edad", "missing_percentage"] == 50.0
    assert result.loc["nombre", "missing_percentage"] == 25.0
    assert result.loc["ciudad", "missing_percentage"] == 0.0

def test_analyze_missing_values_invalid_input():
    # Comprobamos que se produzca un error si no proporcionamos un DataFrame
    with pytest.raises(TypeError):
        analyze_missing_values("esto no es un DataFrame")

def test_analyze_duplicates():
    # Creamos un DataFrame con un registro duplicado
    df = pd.DataFrame({
        "nombre": ["Ana", "Carlos", "Laura", "Ana"],
        "edad": [25, 32, 28, 25],
        "ciudad": ["Madrid", "Barcelona", "Valencia", "Madrid"]
    })

    # Analizamos los registros duplicados
    result = analyze_duplicates(df)

    # Comprobamos que el resultado sea un diccionario
    assert isinstance(result, dict)

    # Comprobamos el número de duplicados
    assert result["duplicate_count"] == 1

    # Comprobamos el porcentaje de duplicados
    assert result["duplicate_percentage"] == 25.0

    # Comprobamos que se ha identificado la fila duplicada
    assert len(result["duplicate_rows"]) == 1
    assert result["duplicate_rows"].iloc[0]["nombre"] == "Ana"

def test_analyze_duplicates_invalid_input():
    # Comprobamos que se produzca un error si no proporcionamos un DataFrame
    with pytest.raises(TypeError):
        analyze_duplicates("esto no es un DataFrame")

def test_analyze_duplicates_empty_dataframe():
    # Creamos un DataFrame vacío
    df = pd.DataFrame(columns=["nombre", "edad"])

    # Analizamos los registros duplicados
    result = analyze_duplicates(df)

    # Comprobamos que no existan duplicados
    assert result["duplicate_count"] == 0
    assert result["duplicate_percentage"] == 0.0
    assert result["duplicate_rows"].empty

def test_get_descriptive_statistics():
    # Creamos un DataFrame con columnas numéricas y categóricas
    df = pd.DataFrame({
        "edad": [20, 30, 40, 50],
        "salario": [20000, 30000, 40000, 50000],
        "nombre": ["Ana", "Carlos", "Laura", "Pedro"]
    })

    # Calculamos las estadísticas descriptivas
    result = get_descriptive_statistics(df)

    # Comprobamos que el resultado sea un DataFrame
    assert isinstance(result, pd.DataFrame)

    # Comprobamos que solo se incluyan columnas numéricas
    assert list(result.columns) == ["edad", "salario"]

    # Comprobamos el número de valores
    assert result.loc["count", "edad"] == 4

    # Comprobamos la media de edad
    assert result.loc["mean", "edad"] == 35.0

    # Comprobamos los valores mínimo y máximo
    assert result.loc["min", "edad"] == 20.0
    assert result.loc["max", "edad"] == 50.0

def test_get_descriptive_statistics_invalid_input():
    # Comprobamos que se produzca un error si no proporcionamos un DataFrame
    with pytest.raises(TypeError):
        get_descriptive_statistics("esto no es un DataFrame")

def test_get_descriptive_statistics_no_numeric_columns():
    # Creamos un DataFrame sin columnas numéricas
    df = pd.DataFrame({
        "nombre": ["Ana", "Carlos", "Laura"],
        "ciudad": ["Madrid", "Barcelona", "Valencia"]
    })

    # Calculamos las estadísticas descriptivas
    result = get_descriptive_statistics(df)

    # Comprobamos que el resultado sea un DataFrame vacío
    assert isinstance(result, pd.DataFrame)
    assert result.empty

def test_analyze_missing_values_empty_dataframe():
    # Creamos un DataFrame vacío
    df = pd.DataFrame(columns=["nombre", "edad"])

    # Analizamos los valores ausentes
    result = analyze_missing_values(df)

    # Comprobamos que el resultado sea un DataFrame
    assert isinstance(result, pd.DataFrame)

    # Comprobamos que los porcentajes sean cero
    assert (result["missing_percentage"] == 0).all()