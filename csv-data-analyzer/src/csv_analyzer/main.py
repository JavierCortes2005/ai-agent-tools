import argparse
from csv_analyzer.analyzer import load_csv
from csv_analyzer.report import generate_report, save_report
from csv_analyzer.visualizer import (
    generate_histograms,
    generate_correlation_heatmap
)

def parse_arguments():
    """
    Configura y obtiene los argumentos proporcionados desde la terminal.
    Returns:
        Los argumentos introducidos por el usuario.
    """

    # Creamos el analizador de argumentos
    parser = argparse.ArgumentParser(
        description="Herramienta para analizar archivos CSV."
    )

    # Añadimos el argumento para indicar la ruta del archivo CSV
    parser.add_argument(
        "file",
        type=str,
        help="Ruta del archivo CSV que queremos analizar."
    )

    # Obtenemos los argumentos introducidos por el usuario
    args = parser.parse_args()

    return args

def main():
    """
    Función principal que ejecuta el analizador CSV.
    """

    # Obtenemos los argumentos introducidos por el usuario
    args = parse_arguments()

    try:
        # Cargamos el archivo CSV
        df = load_csv(args.file)

        # Mostramos información básica del dataset
        print("\nArchivo CSV cargado correctamente.")
        print(f"Número de filas: {df.shape[0]}")
        print(f"Número de columnas: {df.shape[1]}")
        print(f"Columnas: {df.columns.tolist()}")

        # Generamos el informe con los resultados del análisis
        report = generate_report(df)

        # Definimos la ruta donde guardaremos el informe
        output_path = "csv-data-analyzer/reports/report.json"

        # Guardamos el informe en formato JSON
        save_report(report, output_path)

        # Generamos los histogramas de las columnas numéricas
        generate_histograms(df, "csv-data-analyzer/reports")

        # Generamos el mapa de correlaciones
        generate_correlation_heatmap(df, "csv-data-analyzer/reports")

        # Informamos al usuario de que los gráficos se han generado
        print("\nGráficos generados correctamente.")
        print("Ubicación: csv-data-analyzer/reports/")

        # Informamos al usuario de que el informe se ha generado
        print("\nInforme generado correctamente.")
        print(f"Ubicación: {output_path}")

    except FileNotFoundError as error:
        # Mostramos un mensaje si el archivo no existe
        print(f"\nError: {error}")

if __name__ == "__main__":
    main()