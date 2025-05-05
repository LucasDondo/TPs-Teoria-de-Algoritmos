import matplotlib.pyplot as plt
from time_complexity_util import time_algorithm
import numpy as np
from random import seed
from tp2 import word_break
from utils import cargar_diccionario_pickle
from generar_samples import generate_text

# ------------------------- CONFIG --------------------------------- #
SEED = 0  # Semilla para la generación de texto
MIN_TEXT_SIZE = 10  # Tamaño mínimo del texto a generar
MAX_TEXT_SIZE = 10000  # Tamaño del texto a generar
N_SAMPLES = 100  # Número de muestras a generar
RUTA_DICT = "dicts/grande.pkl"  # Ruta al diccionario
WORD_LENGTH = 5  # Longitud promedio de las palabras a generar
DISPERSION = 2  # Dispersión de la longitud de las palabras
# ------------------------------------------------------------------ #

seed(SEED)

# Main: Generar datos y medir tiempos
diccionario = cargar_diccionario_pickle(RUTA_DICT)
text_lengths = np.linspace(
    MIN_TEXT_SIZE, MAX_TEXT_SIZE, N_SAMPLES, dtype=int
)  # Generar tamaños de texto


# Función de generación para usar en time_algorithm
def text(size):
    return generate_text(size, diccionario, WORD_LENGTH, DISPERSION)


# Medimos el tiempo usando los casos generados
times = time_algorithm(word_break, text_lengths, lambda s: (text(s), diccionario))

n = list(times.keys())  # Tamaños de texto generados
m = len(diccionario.keys())  # Número de longitudes en el diccionario
# Ajuste por cuadrados mínimos para O(n * m)
A = np.array([[length * m, 1] for length in n])  # Ajuste para O(n * m)
b = np.array([times[length] for length in n])  # Tiempos medidos

# Resolviendo el sistema de ecuaciones Ax = b
AtA = np.dot(A.T, A)
Atb = np.dot(A.T, b)
c = np.linalg.solve(AtA, Atb)  # Usando numpy para resolver el sistema

print(f"Ajuste por cuadrados mínimos: c_1 = {c[0]}, c_2 = {c[1]}")
error = np.sum((np.dot(A, c) - b) ** 2)  # Calcular el error cuadrático
print(f"Error cuadrático total: {error}")

# Graficar resultados
plt.figure(figsize=(10, 6))
plt.plot(n, list(times.values()), label="Mediciones", color="blue", linewidth=2)
plt.ylim(0, max(0.1, max(times.values())))  # Ajustar el límite superior del eje y
plt.plot(n, c[0] * np.array(n) * m + c[1], "r--", label="Ajuste $O(n \\cdot m)$")
plt.xlabel("Tamaño del texto (n)")
plt.ylabel("Tiempo de ejecución (s)")
plt.title("Análisis de complejidad del algoritmo word_break")
plt.legend()
plt.grid()
plt.show()
