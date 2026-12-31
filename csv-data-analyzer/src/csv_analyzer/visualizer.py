from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

def generate_histograms(df: pd.DataFrame, output_dir: str | Path) -> None:
    """
    Genera histogramas de todas las columnas numéricas.
    Args:
        df: DataFrame que queremos visualizar.
        output_dir: Carpeta donde se guardarán los gráficos.
    """

    # Comprobamos que el objeto recibido sea un DataFrame
    if not isinstance(df, pd.DataFrame):
        raise TypeError("El objeto proporcionado debe ser un DataFrame.")

    # Seleccionamos las columnas numéricas
    numeric_df = df.select_dtypes(include="number")

    # Comprobamos que existan columnas numéricas
    if numeric_df.empty:
        raise ValueError("El dataset no contiene columnas numéricas.")

    # Creamos la carpeta de salida si no existe
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Generamos un histograma para cada columna numérica
    for column in numeric_df.columns:

        # Creamos la figura
        plt.figure(figsize=(8, 5))

        # Generamos el histograma ignorando los valores ausentes
        plt.hist(
            numeric_df[column].dropna(),
            bins=10,
            edgecolor="black"
        )

        # Añadimos títulos y etiquetas
        plt.title(f"Distribución de {column}")
        plt.xlabel(column)
        plt.ylabel("Frecuencia")

        # Ajustamos el diseño
        plt.tight_layout()

        # Guardamos el gráfico como imagen PNG
        plt.savefig(output_path / f"{column}_histogram.png")

        # Cerramos la figura para liberar memoria
        plt.close()

def generate_correlation_heatmap(
    df: pd.DataFrame,
    output_dir: str | Path
) -> None:
    """
    Genera un mapa de calor con las correlaciones entre variables numéricas.
    Args:
        df: DataFrame que queremos visualizar.
        output_dir: Carpeta donde se guardará el gráfico.
    """

    # Comprobamos que el objeto recibido sea un DataFrame
    if not isinstance(df, pd.DataFrame):
        raise TypeError("El objeto proporcionado debe ser un DataFrame.")

    # Seleccionamos las columnas numéricas
    numeric_df = df.select_dtypes(include="number")

    # Comprobamos que existan al menos dos columnas numéricas
    if numeric_df.shape[1] < 2:
        raise ValueError(
            "Se necesitan al menos dos columnas numéricas para calcular correlaciones."
        )

    # Comprobamos que existan registros para calcular las correlaciones
    if numeric_df.empty:
        raise ValueError(
            "El dataset no contiene registros para calcular correlaciones."
        )

    # Calculamos la matriz de correlaciones
    correlation_matrix = numeric_df.corr()

    # Creamos la carpeta de salida si no existe
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Creamos la figura
    plt.figure(figsize=(8, 6))

    # Representamos la matriz de correlaciones
    plt.imshow(
        correlation_matrix,
        cmap="coolwarm",
        vmin=-1,
        vmax=1
    )

    # Añadimos una barra de colores
    plt.colorbar(label="Correlación")

    # Añadimos los nombres de las variables a los ejes
    plt.xticks(
        range(len(correlation_matrix.columns)),
        correlation_matrix.columns,
        rotation=45,
        ha="right"
    )

    plt.yticks(
        range(len(correlation_matrix.columns)),
        correlation_matrix.columns
    )

    # Añadimos los valores numéricos dentro de cada celda
    for i in range(len(correlation_matrix.columns)):
        for j in range(len(correlation_matrix.columns)):
            plt.text(
                j,
                i,
                f"{correlation_matrix.iloc[i, j]:.2f}",
                ha="center",
                va="center",
                color="black"
            )

    # Añadimos el título
    plt.title("Mapa de correlaciones")

    # Ajustamos el diseño
    plt.tight_layout()

    # Guardamos el gráfico
    plt.savefig(output_path / "correlation_heatmap.png")

    # Cerramos la figura para liberar memoria
    plt.close()