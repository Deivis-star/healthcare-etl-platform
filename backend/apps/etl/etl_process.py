
import pandas as pd
import numpy as np
from pathlib import Path

DATASET = Path("../../datasets/dataset_clinico.csv")

def clean_dataset():
    df = pd.read_csv(DATASET)

    print("Registros originales:", len(df))

    # Eliminar duplicados
    df = df.drop_duplicates()

    # Conversión de tipos
    numeric_cols = [
        "edad", "peso", "altura", "glucosa",
        "colesterol", "presión_sistólica",
        "presión_diastólica"
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Reemplazar nulos
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())

    # Normalizar sexo
    df["sexo"] = df["sexo"].astype(str).str.upper()

    # Corregir diagnósticos
    df["diagnóstico_preliminar"] = (
        df["diagnóstico_preliminar"]
        .astype(str)
        .str.lower()
        .replace({
            "hipertencion": "hipertensión",
            "hipertensíon": "hipertensión"
        })
    )

    # Calcular IMC
    df["IMC"] = df["peso"] / (df["altura"] ** 2)

    # Clasificación riesgo
    def classify(row):
        if row["glucosa"] > 300 or row["presión_sistólica"] > 180:
            return "Crítico"
        elif row["glucosa"] > 200:
            return "Alto"
        elif row["glucosa"] > 120:
            return "Medio"
        return "Bajo"

    df["riesgo_enfermedad"] = df.apply(classify, axis=1)

    output = Path("../../datasets/dataset_clean.csv")
    df.to_csv(output, index=False)

    print("Dataset limpio generado")
    print("Registros finales:", len(df))

if __name__ == "__main__":
    clean_dataset()
