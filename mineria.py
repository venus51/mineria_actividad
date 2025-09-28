import pandas as pd
import numpy as np
import random

# Fijamos semilla para reproducibilidad
np.random.seed(42)

# Número de registros
n = 500

# Variables demográficasS
edad = np.random.randint(16, 40, n)  # Edad entre 16 y 40
genero = np.random.choice(["Masculino", "Femenino", "Otro"], n, p=[0.45, 0.45, 0.10])
estado_civil = np.random.choice(["Soltero", "Casado", "Unión libre"], n)

# Variables académicas
promedio = np.round(np.random.normal(3.2, 0.5, n), 2)  # Promedio ~ distribución normal
creditos_aprobados = np.random.randint(0, 160, n)  # Acumulados
asistencia = np.random.randint(40, 100, n)  # Porcentaje de asistencia

# Variables financieras
estrato = np.random.choice([1, 2, 3, 4, 5, 6], n, p=[0.1,0.2,0.3,0.2,0.15,0.05])
ingreso_familiar = np.random.normal(2000000, 800000, n).astype(int)  # en pesos colombianos
beca = np.random.choice(["Sí", "No"], n, p=[0.3, 0.7])


# Variable objetivo
desercion = np.random.choice(["Sí", "No"], n, p=[0.35, 0.65])

# Crear DataFrame
df = pd.DataFrame({
    "Edad": edad,
    "Género": genero,
    "EstadoCivil": estado_civil,
    "Promedio": promedio,
    "CréditosAprobados": creditos_aprobados,
    "Asistencia(%)": asistencia,
    "Estrato": estrato,
    "IngresoFamiliar": ingreso_familiar,
    "Beca": beca,
    "Deserción": desercion
})

# Introducir valores nulos
for col in ["Promedio", "IngresoFamiliar", "Asistencia(%)"]:
    df.loc[df.sample(frac=0.05).index, col] = np.nan  # 5% de valores nulos

# Introducir valores atípicos
df.loc[random.sample(range(n), 5), "IngresoFamiliar"] = [10000000, 15000000, 50000, 80000000, 1000]
df.loc[random.sample(range(n), 5), "Promedio"] = [0, 0.5, 5.5, 6, -1]

# Guardar CSV
df.to_csv("datos_desercion.csv", index=False)

print(df.head(10))
