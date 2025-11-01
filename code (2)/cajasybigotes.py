import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Asumimos que df_imputado ya está cargado y limpio.
# (Usamos el código de imputación anterior para asegurar el contexto)
df = pd.read_csv('diabetes.csv')
cols_a_imputar = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
df_imputado = df.copy()
df_imputado[cols_a_imputar] = df_imputado[cols_a_imputar].replace(0, np.nan)
medianas = df_imputado[cols_a_imputar].median()
df_imputado = df_imputado.fillna(medianas)

# Variables predictoras a graficar
variables = ['Pregnancies', 'Glucose', 'BloodPressure', 'BMI', 'Age']

# Crear subgráficos
fig, axes = plt.subplots(3, 3, figsize=(18, 15))  # Cambiado a 3x3 para tener más espacio
fig.suptitle('Diagramas de Cajas por Resultado de Diabetes (Outcome)', fontsize=18)
axes = axes.flatten()

# Graficar cada variable contra el Outcome
for i, col in enumerate(df_imputado.columns.drop('DiabetesPedigreeFunction')):
    if col != 'Outcome':
        sns.boxplot(x='Outcome', y=col, data=df_imputado, ax=axes[i], palette=['#4daf4a', '#e41a1c'])
        axes[i].set_title(f'{col} vs. Resultado', fontsize=14)
        axes[i].set_xlabel('Resultado (0=No Diabetes, 1=Diabetes)', fontsize=12)
        axes[i].set_ylabel(col, fontsize=12)

# Ocultar el último subgráfico si no se usa
axes[-1].axis('off')

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()