# create venv
# - python -m venv .venv
import pandas as pd

def process_file():
    # read the file
    df = pd.read_csv('diabetes.csv')

    # display the first 5 rows
    print(df.head())
    print("-" * 50)

    print("Description of the data:")
    print(df.describe())


    # Columns where Zero is an invalid value medically speaking
    cols_problema = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
    print("Counting Zeros per column:")
    print("-" * 60)

    conteo_ceros = {}
    for col in cols_problema:
    # Usar .sum() en una serie booleana (True es 1, False es 0)
        num_ceros = (df[col] == 0).sum()
        conteo_ceros[col] = num_ceros
        print(f"| {col:15} | {num_ceros:^10} | {num_ceros/len(df)*100:.2f}% del total |")

    print("-" * 60)

    # Mostrar el total de filas y la cantidad de filas afectadas
    total_filas = len(df)
    filas_con_al_menos_un_cero = df[cols_problema].apply(lambda x: (x == 0).any(), axis=1).sum()

    print(f"Total de Filas en el Dataset: {total_filas}")
    print(f"Filas con al menos un Cero problemático: {filas_con_al_menos_un_cero}")

    #qué hacemos con tantos ceros?


if __name__ == "__main__":
    process_file()