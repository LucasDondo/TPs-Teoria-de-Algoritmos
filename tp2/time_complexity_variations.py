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
MAX_TEXT_SIZE = 10000  # Tamaño máximo del texto a generar  
N_SAMPLES = 100  # Número de muestras a generar  
RUTA_DICT = "dict/grande.pkl"  # Ruta al diccionario  
WORD_LENGTHS = [5]  # Variabilidad de longitudes promedio de palabras  
DISPERSIONS = [0, 1, 2, 4]    # Variabilidad de dispersión de la longitud de palabras  
# ------------------------------------------------------------------ #  

seed(SEED)  

# Cargar diccionario  
diccionario = cargar_diccionario_pickle(RUTA_DICT)  
text_lengths = np.linspace(MIN_TEXT_SIZE, MAX_TEXT_SIZE, N_SAMPLES, dtype=int)  # Generar tamaños de texto  

# Almacenar resultados de tiempos y ajustes  
results = {}  

# Iterar sobre combinaciones de WORD_LENGTH y DISPERSION  
for WORD_LENGTH in WORD_LENGTHS:  
    for DISPERSION in DISPERSIONS:  
        
        # Función de generación adecuada para cada combinación  
        def text(size):  
            return generate_text(size, diccionario, WORD_LENGTH, DISPERSION)  
        
        # Medimos el tiempo usando los casos generados  
        times = time_algorithm(word_break, text_lengths, lambda s: (text(s), diccionario))  

        # Almacenar los tiempos para esta combinación  
        results[(WORD_LENGTH, DISPERSION)] = times  

        # Extraer los valores para mínimos cuadrados  
        n = list(times.keys())  # Tamaños de texto generados  
        m = len(diccionario.keys())  # Número de longitudes en el diccionario  
        # Ajuste por mínimos cuadrados para O(n * m)  
        A = np.array([[length * m, 1] for length in n])  # Ajuste para O(n * m)  
        b = np.array([times[length] for length in n])  # Tiempos medidos  

        # Resolviendo el sistema de ecuaciones Ax = b  
        AtA = np.dot(A.T, A)  
        Atb = np.dot(A.T, b)  
        c = np.linalg.solve(AtA, Atb)  # Usando numpy para resolver el sistema  

        # Cálculo del error cuadrático  
        error = np.sum((np.dot(A, c) - b) ** 2)  # Calcular el error cuadrático  
        print(f"Ajuste por cuadrados mínimos para LONG_LENGTH={WORD_LENGTH}, DISPERSION={DISPERSION}: c_1 = {c[0]:.4f}, c_2 = {c[1]:.4f}, Error cuadrático = {error:.2e}")  

# Graficar resultados  
plt.figure(figsize=(12, 8))  
for (WORD_LENGTH, DISPERSION), times in results.items():  
    # Incluir el error cuadrático en la etiqueta  
    error = np.sum((np.dot(A, c) - b) ** 2)  # Cálculo del error cuadrático  
    label = f'WL: {WORD_LENGTH}, Disp: {DISPERSION}, Error: {error:.2e}'  # Formato de la etiqueta  
    plt.plot(list(times.keys()), list(times.values()), label=label, linewidth=2) 

# Ajustar la curva general para todos los datos (usamos todos los 'n' y 'times' en un solo ajuste)  
all_n = np.concatenate([list(times.keys()) for times in results.values()])  
all_b = np.concatenate([np.array(list(times.values())) for times in results.values()])  
# Ajuste por mínimos cuadrados para la curva general  
all_A = np.array([[length * len(diccionario.keys()), 1] for length in all_n])  # Ajuste para O(n * m)  
all_AtA = np.dot(all_A.T, all_A)  
all_Atb = np.dot(all_A.T, all_b)  
c_general = np.linalg.solve(all_AtA, all_Atb)  # Resolviendo el sistema globalmente  
# Graficar la curva ajustada  
plt.plot(all_n, c_general[0] * np.array(all_n) * len(diccionario.keys()) + c_general[1], 'r--', label='Ajuste global $O(n \\cdot m)$', linewidth=2)  

plt.ylim(0, max(0.1, max(max(times.values()) for times in results.values())))  # Ajustar el límite superior del eje y  
plt.xlabel('Tamaño del texto (n)')  
plt.ylabel('Tiempo de ejecución (s)')  
plt.title(f'Análisis de complejidad del algoritmo word_break,\n'  
          'variando Longitud Promedio de Palabra (WL) y Dispersión')  
plt.legend(title='Mediciones')  
plt.grid()  
plt.show()