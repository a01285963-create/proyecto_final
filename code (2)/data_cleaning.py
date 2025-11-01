# create venv
# - python -m venv .venv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def process_file():
    # read the file
    df = pd.read_csv('diabetes.csv')
    print("--- Estadísticas Descriptivas Iniciales ---")
    print(df.describe())

    cols_a_imputar = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']

# Crear una copia del DataFrame para trabajar y mantener el original intacto
    df_imputado = df.copy()

    print("--- Proceso de Imputación de Valores Cero por la Mediana ---")

    # 1. Reemplazar los 0s con NaN (Not a Number)
    df_imputado[cols_a_imputar] = df_imputado[cols_a_imputar].replace(0, np.nan)

    # 2. Calcular la Mediana para cada columna (ignora NaN automáticamente)
    medianas = df_imputado[cols_a_imputar].median()

    print("\nMedianas calculadas (valores que se usarán para la imputación):")
    print(medianas.to_string())

    # 3. Rellenar los valores NaN (los 0s originales) con la Mediana calculada
    df_imputado = df_imputado.fillna(medianas)

    print("\nEstadísticas Descriptivas después de la Imputación:")
    print("-" * 60)
    print(df_imputado.describe().round(2).T)

    # 4. Verificar que no haya ceros en las columnas imputadas (el nuevo mínimo debería ser > 0)
    print("\nVerificación de los Valores Mínimos Post-Imputación:")
    print(df_imputado[cols_a_imputar].min())

if __name__ == "__main__":
    process_file()