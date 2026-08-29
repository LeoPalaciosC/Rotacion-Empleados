"""Genera un archivo de datos de ejemplo para el notebook de rotación.

El notebook `Manipulación de datos Rotación.ipynb` lee `datos/rotacion.xlsx`,
un archivo que no se distribuye en el repositorio. Este script crea un conjunto
de datos SINTÉTICO con el mismo esquema (24 columnas, 1470 registros) para que
el notebook pueda ejecutarse de principio a fin en un entorno limpio.

Los valores son aleatorios y NO representan datos reales de colaboradores.

Uso:
    python generar_datos_ejemplo.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

N_FILAS = 1470
SEMILLA = 42


def generar_dataframe() -> pd.DataFrame:
    rng = np.random.default_rng(SEMILLA)

    cargos = [
        "Ejecutivo_Ventas",
        "Investigador_Cientifico",
        "Tecnico_Laboratorio",
        "Representante_Salud",
        "Director_Manofactura",
        "Gerente",
        "Representante_Ventas",
        "Director_Investigación",
        "Recursos_Humanos",
    ]

    datos = {
        "Rotación": rng.choice(["Si", "No"], size=N_FILAS, p=[0.16, 0.84]),
        "Edad": rng.integers(18, 60, size=N_FILAS),
        "Viaje de Negocios": rng.choice(
            ["Raramente", "Frecuentemente", "No_Viaja"], size=N_FILAS, p=[0.7, 0.19, 0.11]
        ),
        "Departamento": rng.choice(["Ventas", "IyD", "RH"], size=N_FILAS, p=[0.3, 0.65, 0.05]),
        "Distancia_Casa": rng.integers(1, 30, size=N_FILAS),
        "Educación": rng.integers(1, 6, size=N_FILAS),
        "Campo_Educación": rng.choice(
            ["Ciencias", "Otra", "Salud", "Mercadeo", "Técnico", "Recursos_Humanos"],
            size=N_FILAS,
        ),
        "Satisfacción_Ambiental": rng.integers(1, 5, size=N_FILAS),
        "Genero": rng.choice(["F", "M"], size=N_FILAS, p=[0.4, 0.6]),
        "Cargo": rng.choice(cargos, size=N_FILAS),
        "Satisfación_Laboral": rng.integers(1, 5, size=N_FILAS),
        "Estado_Civil": rng.choice(["Soltero", "Casado", "Divorciado"], size=N_FILAS),
        "Ingreso_Mensual": rng.integers(1000, 20000, size=N_FILAS),
        "Trabajos_Anteriores": rng.integers(0, 9, size=N_FILAS),
        "Horas_Extra": rng.choice(["Si", "No"], size=N_FILAS, p=[0.28, 0.72]),
        "Porcentaje_aumento_salarial": rng.integers(11, 26, size=N_FILAS),
        "Rendimiento_Laboral": rng.integers(3, 5, size=N_FILAS),
        "Años_Experiencia": rng.integers(0, 40, size=N_FILAS),
        "Capacitaciones": rng.integers(0, 7, size=N_FILAS),
        "Equilibrio_Trabajo_Vida": rng.integers(1, 5, size=N_FILAS),
        "Antigüedad": rng.integers(0, 40, size=N_FILAS),
        "Antigüedad_Cargo": rng.integers(0, 18, size=N_FILAS),
        "Años_ultima_promoción": rng.integers(0, 15, size=N_FILAS),
        "Años_acargo_con_mismo_jefe": rng.integers(0, 17, size=N_FILAS),
    }
    return pd.DataFrame(datos)


def main() -> None:
    destino = Path(__file__).resolve().parent / "datos" / "rotacion.xlsx"
    destino.parent.mkdir(parents=True, exist_ok=True)
    df = generar_dataframe()
    df.to_excel(destino, index=False)
    print(f"Datos de ejemplo generados: {destino} ({df.shape[0]} filas, {df.shape[1]} columnas)")


if __name__ == "__main__":
    main()
