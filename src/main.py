"""
Semana 15 - Artefacto del entorno
Reto colaborativo: comunicacion de resultados con recursos visuales

Este archivo contiene errores intencionales.
El equipo debe corregirlos, ejecutar el programa y documentar los ajustes.
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "produccion_fincas.csv"
OUTPUT_DIR = BASE_DIR / "resultados"
REPORT_FILE = OUTPUT_DIR / "reporte_resultados.txt"


def cargar_datos():
    """Carga el archivo CSV del proyecto."""
    # ERROR INTENCIONAL 1 corregido:
    # Se usaba DATAFILE en lugar de DATA_FILE.
    df = pd.read_csv(DATA_FILE)
    return df


def calcular_resumen(df):
    """Calcula indicadores principales para comunicar resultados."""
    # ERROR INTENCIONAL 2 corregido:
    # La columna 'cantidad_total' no existe. Usamos las reales del CSV.
    total_por_producto = df.groupby("producto")["cantidad"].sum().sort_values(ascending=False)

    # ERROR INTENCIONAL 3 corregido:
    # La columna 'fincas' no existe. El nombre correcto es 'finca'.
    total_por_finca = df.groupby("finca")["cantidad"].sum().sort_values(ascending=False)

    promedio_por_zona = df.groupby("zona")["cantidad"].mean().sort_values(ascending=False)

    return total_por_producto, total_por_finca, promedio_por_zona


def construir_reporte(total_por_producto, total_por_finca, promedio_por_zona):
    """Construye un texto de reporte para guardar y presentar."""
    lineas = []
    lineas.append("REPORTE DE RESULTADOS - SEMANA 15")
    lineas.append("Reto colaborativo y comunicacion visual")
    lineas.append("=" * 55)

    lineas.append("\n1. Total producido por producto")
    lineas.append(str(total_por_producto))

    lineas.append("\n2. Total producido por finca")
    lineas.append(str(total_por_finca.head(8)))

    lineas.append("\n3. Promedio de cantidad por zona")
    lineas.append(str(promedio_por_zona))

    lineas.append("\n4. Interpretacion para la presentacion")
    lineas.append("El equipo debe explicar que producto o finca obtuvo mayor produccion,")
    lineas.append("que grafico ayuda a comunicar mejor el resultado y que decision podria")
    lineas.append("tomar la comunidad con base en estos datos.")

    # ERROR INTENCIONAL 4 corregido:
    # Ahora retornamos el texto final.
    return "\n".join(lineas)


def guardar_reporte(reporte):
    """Guarda el reporte en la carpeta resultados."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    REPORT_FILE.write_text(reporte, encoding="utf-8")
    print("Reporte generado en:", REPORT_FILE)


def main():
    df = cargar_datos()
    total_por_producto, total_por_finca, promedio_por_zona = calcular_resumen(df)
    reporte = construir_reporte(total_por_producto, total_por_finca, promedio_por_zona)
    guardar_reporte(reporte)
    print("\nResumen generado correctamente.")


if __name__ == "__main__":
    main()
