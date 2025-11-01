import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Cargar el archivo CSV
df = pd.read_csv('diabetes.csv')

# Definir las variables a graficar
variables = ['Age', 'Pregnancies']

# Crear una figura con dos subgráficos (uno para cada variable)
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle('Histogramas de Distribución', fontsize=16)

# Histograma para la Edad
sns.histplot(df['Age'], kde=True, bins=30, ax=axes[0], color='lightcoral')
axes[0].set_title('Distribución de la Edad', fontsize=14)
axes[0].set_xlabel('Edad (Años)', fontsize=12)
axes[0].set_ylabel('Frecuencia', fontsize=12)

# Histograma para el Número de Embarazos
sns.histplot(df['Pregnancies'], kde=True, bins=15, ax=axes[1], color='skyblue')
axes[1].set_title('Distribución del Número de Embarazos', fontsize=14)
axes[1].set_xlabel('Número de Embarazos', fontsize=12)
axes[1].set_ylabel('Frecuencia', fontsize=12)

plt.tight_layout(rect=[0, 0, 1, 0.95]) # Ajustar diseño
plt.show()