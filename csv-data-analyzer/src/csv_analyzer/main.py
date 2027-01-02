import argparse
import pandas as pd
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


def main(file_path: str, output_dir: str = "csv-data-analyzer/reports"):
    """
    Función principal que ejecuta el analizador CSV.
    """

    try:
        # Cargamos el archivo CSV
        df = load_csv(file_path)

        # Mostramos información básica del dataset
        print("\nArchivo CSV cargado correctamente.")
        print(f"Número de filas: {df.shape[0]}")
        print(f"Número de columnas: {df.shape[1]}")
        print(f"Columnas: {df.columns.tolist()}")

        # Generamos el informe con los resultados del análisis
        report = generate_report(df)

        # Definimos la ruta donde guardaremos el informe
        output_path = f"{output_dir}/report.json"

        # Guardamos el informe en formato JSON
        save_report(report, output_path)

        print("\nInforme generado correctamente.")
        print(f"Ubicación: {output_path}")

        # Seleccionamos las columnas numéricas del dataset
        numeric_df = df.select_dtypes(include="number")

        # Eliminamos las columnas numéricas que no contienen datos válidos
        valid_numeric_columns = numeric_df.dropna(axis=1, how="all")

        # Comprobamos si existen columnas numéricas con datos
        if not numeric_df.empty and numeric_df.notna().any().any():

            # Generamos los histogramas
            generate_histograms(valid_numeric_columns, output_dir)

            print("\nHistogramas generados correctamente.")

            # Comprobamos que existan al menos dos columnas numéricas con datos
            if valid_numeric_columns.shape[1] >= 2:

                # Generamos el mapa de correlaciones
                generate_correlation_heatmap(
                    df,
                    output_dir
                )

                print("Mapa de correlaciones generado correctamente.")

            else:
                print(
                    "No se ha generado el mapa de correlaciones: "
                    "se necesitan al menos dos columnas numéricas."
                )

        else:
            print(
                "\nNo se han generado gráficos: "
                "no existen columnas numéricas con datos."
            )

        print("\nProceso de análisis finalizado.")
        print("Resultados guardados en: csv-data-analyzer/reports/")

    except FileNotFoundError as error:
        # Mostramos un mensaje si el archivo no existe
        print(f"\nError: {error}")


if __name__ == "__main__":
    args = parse_arguments()
    main(args.file)
