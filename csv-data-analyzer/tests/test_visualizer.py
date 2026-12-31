from pathlib import Path
import pandas as pd
import pytest
from csv_analyzer.visualizer import (
    generate_histograms,
    generate_correlation_heatmap
)

def test_generate_histograms(tmp_path):
    # Creamos un DataFrame con dos columnas numéricas
    df = pd.DataFrame({
        "edad": [20, 25, 30, 35, 40],
        "salario": [20000, 25000, 30000, 35000, 40000]
    })

    # Utilizamos una carpeta temporal para guardar los gráficos
    output_dir = tmp_path / "reports"

    # Generamos los histogramas
    generate_histograms(df, output_dir)

    # Comprobamos que se ha generado el histograma de edad
    assert (output_dir / "edad_histogram.png").is_file()

    # Comprobamos que se ha generado el histograma de salario
    assert (output_dir / "salario_histogram.png").is_file()

def test_generate_histograms_no_numeric_columns():
    # Creamos un DataFrame que solo contiene columnas de texto
    df = pd.DataFrame({
        "nombre": ["Ana", "Carlos", "Laura"],
        "ciudad": ["Madrid", "Barcelona", "Valencia"]
    })

    # Comprobamos que se produzca un error si no hay columnas numéricas
    with pytest.raises(ValueError):
        generate_histograms(df, "test_reports")

def test_generate_correlation_heatmap(tmp_path):
    # Creamos un DataFrame con tres columnas numéricas
    df = pd.DataFrame({
        "edad": [20, 25, 30, 35, 40],
        "salario": [20000, 25000, 30000, 35000, 40000],
        "experiencia": [1, 3, 5, 7, 9]
    })

    # Definimos una carpeta temporal para guardar el gráfico
    output_dir = tmp_path / "reports"

    # Generamos el mapa de calor
    generate_correlation_heatmap(df, output_dir)

    # Comprobamos que el archivo se haya generado
    assert (output_dir / "correlation_heatmap.png").is_file()

def test_generate_correlation_heatmap_insufficient_columns():
    # Creamos un DataFrame con una única columna numérica
    df = pd.DataFrame({
        "edad": [20, 25, 30, 35, 40],
        "nombre": ["Ana", "Carlos", "Laura", "Pedro", "Marta"]
    })

    # Comprobamos que se produzca un error por falta de columnas numéricas
    with pytest.raises(ValueError):
        generate_correlation_heatmap(df, "test_reports")

def test_generate_correlation_heatmap_invalid_input():
    # Comprobamos que se produzca un error si no proporcionamos un DataFrame
    with pytest.raises(TypeError):
        generate_correlation_heatmap("esto no es un DataFrame", "test_reports")

def test_generate_histograms_empty_dataframe(tmp_path):
    # Creamos un DataFrame vacío con una columna numérica
    df = pd.DataFrame({
        "edad": pd.Series(dtype="int64")
    })

    # Definimos una carpeta temporal para los gráficos
    output_dir = tmp_path / "reports"

    # Comprobamos que se produzca un error porque no hay datos
    with pytest.raises(ValueError):
        generate_histograms(df, output_dir)

def test_generate_correlation_heatmap_empty_dataframe(tmp_path):
    # Creamos un DataFrame vacío con dos columnas numéricas
    df = pd.DataFrame({
        "edad": pd.Series(dtype="int64"),
        "salario": pd.Series(dtype="float64")
    })

    # Definimos una carpeta temporal para guardar el gráfico
    output_dir = tmp_path / "reports"

    # Comprobamos que se produzca un error porque no hay datos
    with pytest.raises(ValueError):
        generate_correlation_heatmap(df, output_dir)