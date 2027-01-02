import pandas as pd
from csv_analyzer.main import main

def test_main_generates_report_and_graphs(tmp_path, capsys):
    # Creamos un DataFrame de prueba
    df = pd.DataFrame({
        "edad": [25, 30, 35],
        "salario": [25000, 30000, 35000]
    })

    # Guardamos el DataFrame en un archivo CSV temporal
    csv_path = tmp_path / "sample.csv"
    df.to_csv(csv_path, index=False)

    # Definimos el directorio de salida
    output_dir = tmp_path / "reports"

    # Ejecutamos la función principal
    main(str(csv_path), str(output_dir))

    # Capturamos los mensajes mostrados por pantalla
    captured = capsys.readouterr()

    # Comprobamos que se haya generado el informe
    assert (output_dir / "report.json").exists()

    # Comprobamos que se hayan generado los histogramas
    assert (output_dir / "edad_histogram.png").exists()
    assert (output_dir / "salario_histogram.png").exists()

    # Comprobamos que se haya generado el mapa de correlaciones
    assert (output_dir / "correlation_heatmap.png").exists()

    # Comprobamos los mensajes de salida
    assert "Archivo CSV cargado correctamente." in captured.out
    assert "Informe generado correctamente." in captured.out

def test_main_file_not_found(capsys):
    # Definimos una ruta de un archivo inexistente
    file_path = "archivo_inexistente.csv"

    # Ejecutamos la función principal
    main(file_path)

    # Capturamos los mensajes mostrados por pantalla
    captured = capsys.readouterr()

    # Comprobamos que se muestre el mensaje de error
    assert "Error:" in captured.out
    assert "No se ha encontrado el archivo" in captured.out

def test_main_single_numeric_column(tmp_path, capsys):
    # Creamos un DataFrame con una sola columna numérica
    df = pd.DataFrame({
        "nombre": ["Ana", "Carlos", "Laura"],
        "edad": [25, 30, 35]
    })

    # Guardamos el DataFrame en un CSV temporal
    csv_path = tmp_path / "single_numeric.csv"
    df.to_csv(csv_path, index=False)

    # Definimos el directorio de salida
    output_dir = tmp_path / "reports"

    # Ejecutamos la función principal
    main(str(csv_path), str(output_dir))

    # Capturamos los mensajes mostrados por pantalla
    captured = capsys.readouterr()

    # Comprobamos que se haya generado el histograma
    assert (output_dir / "edad_histogram.png").exists()

    # Comprobamos que no se haya generado el mapa de correlaciones
    assert not (output_dir / "correlation_heatmap.png").exists()

    # Comprobamos que se muestre el mensaje correspondiente
    assert "se necesitan al menos dos columnas numéricas" in captured.out

def test_main_no_valid_numeric_data(tmp_path, capsys):
    # Creamos un DataFrame con columnas numéricas sin datos válidos
    df = pd.DataFrame({
        "nombre": ["Ana", "Carlos", "Laura"],
        "edad": [None, None, None],
        "salario": [None, None, None]
    })

    # Guardamos el DataFrame en un CSV temporal
    csv_path = tmp_path / "empty_numeric.csv"
    df.to_csv(csv_path, index=False)

    # Definimos el directorio de salida
    output_dir = tmp_path / "reports"

    # Ejecutamos la función principal
    main(str(csv_path), str(output_dir))

    # Capturamos los mensajes mostrados por pantalla
    captured = capsys.readouterr()

    # Comprobamos que se haya generado el informe
    assert (output_dir / "report.json").exists()

    # Comprobamos que no se hayan generado gráficos
    assert not list(output_dir.glob("*.png"))

    # Comprobamos el mensaje mostrado
    assert "no existen columnas numéricas con datos" in captured.out

def test_main_one_numeric_column_with_data(tmp_path, capsys):
    # Creamos un DataFrame con una columna numérica válida y otra vacía
    df = pd.DataFrame({
        "nombre": ["Ana", "Carlos", "Laura"],
        "edad": [25, 30, 35],
        "salario": [None, None, None]
    })

    # Guardamos el DataFrame en un CSV temporal
    csv_path = tmp_path / "partial_numeric.csv"
    df.to_csv(csv_path, index=False)

    # Definimos el directorio de salida
    output_dir = tmp_path / "reports"

    # Ejecutamos la función principal
    main(str(csv_path), str(output_dir))

    # Capturamos los mensajes mostrados por pantalla
    captured = capsys.readouterr()

    # Comprobamos que se haya generado el histograma de edad
    assert (output_dir / "edad_histogram.png").exists()

    # Comprobamos que no se haya generado el histograma de salario
    assert not (output_dir / "salario_histogram.png").exists()

    # Comprobamos que no se haya generado el mapa de correlaciones
    assert not (output_dir / "correlation_heatmap.png").exists()

    # Comprobamos que se muestre el mensaje correspondiente
    assert "se necesitan al menos dos columnas numéricas" in captured.out
