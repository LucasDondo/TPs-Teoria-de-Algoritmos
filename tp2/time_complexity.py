# test_complexity.py  
from random import seed, choice, randint  
import matplotlib.pyplot as plt  
from time_complexity_util import time_algorithm
import time  
import os  
import numpy as np  
from tp2 import word_break  
from utils import cargar_diccionario_pickle  

# Este parámetro controla cuántas veces se ejecuta el algoritmo para cada tamaño  
RUNS_PER_SIZE = 5
# Número máximo de procesos a usar  
MAX_WORKERS = max(1, (os.cpu_count() or 0) // 4)  

# Configuración  
seed(11001)  
RUTA_DICT = "dict/grande.pkl"  # Ruta al diccionario en formato pickle 
diccionario = cargar_diccionario_pickle(RUTA_DICT)  # Diccionario: {longitud: {palabras}}

def generate_text(target_length, dictionary, word_length, dispersion=0):  
    """  
    Genera un único texto de longitud específica compuesto por palabras del diccionario.  
    Controla la longitud y dispersión de las palabras.  
    
    Args:  
        target_length (int): Longitud total del texto a generar.  
        dictionary (dict): Diccionario que contiene listas de palabras por longitud.  
        word_length (int): Longitud promedio de las palabras a generar.  
        dispersion (int): Rango de variación en la longitud de las palabras.  
    
    Returns:  
        str: Texto generado que consiste en la cantidad específica de palabras.  
    """  
    caso = []  
    current_length = 0  
    
    while current_length < target_length:  
        # Calcular una longitud de palabra aleatoria basada en la longitud promedio y dispersión  
        adjusted_length = word_length + randint(-dispersion, dispersion)  
        # Asegurarse de que la longitud de la palabra es válida  
        adjusted_length = max(1, adjusted_length)  # Prevenir valores negativos o cero  
        
        if adjusted_length in dictionary and dictionary[adjusted_length]:  # Verifique si hay palabras  
            palabra = choice(list(dictionary[adjusted_length]))  # Elegir una palabra al azar  
            caso.append(palabra)  # Agregar la palabra al texto  
            current_length += len(palabra)  # Incrementar la longitud actual  

        # Verificar si superamos la longitud deseada  
        if current_length > target_length:  
            caso = caso[:-1]  # Quitar la última palabra que excede la longitud  
            break  

    # Unir las palabras en un solo texto  
    return ''.join(caso) if current_length == target_length else ''  # Asegurar longitud exacta  

# Definición de los parámetros de longitud de texto  
WORD_LENGTH = 5  
DISPERSION = 2   
diccionario = cargar_diccionario_pickle(RUTA_DICT)  # Cargar el diccionario

# Main: Generar datos y medir tiempos  
TARGET_LENGTHS = np.linspace(1, 5000, 1000).astype(int)  # Rangos de longitud de texto  

# Función de generación para usar en time_algorithm  
def f(size):  
    return generate_text(size, diccionario, WORD_LENGTH, DISPERSION)

texto = generate_text(5000, diccionario, WORD_LENGTH, DISPERSION)

# Medimos el tiempo usando los casos generados  
times = time_algorithm(word_break, TARGET_LENGTHS, lambda s: (f(s), diccionario))

m = len(diccionario.keys())  # Número de longitudes en el diccionario
sizes = list(times.keys())  # Tamaños de texto generados
# Ajuste por cuadrados mínimos para O(n * m)  
A = np.array([[n * m, 1] for n in sizes])  # Ajuste para O(n * m)  
b = np.array([times[size] for size in sizes])  # Tiempos medidos  

# Resolviendo el sistema de ecuaciones Ax = b  
AtA = np.dot(A.T, A)  
Atb = np.dot(A.T, b)  
c = np.linalg.solve(AtA, Atb)  # Usando numpy para resolver el sistema  

print(f"Ajuste por cuadrados mínimos: c_1 = {c[0]}, c_2 = {c[1]}")  
error = np.sum((np.dot(A, c) - b) ** 2)  # Calcular el error cuadrático  
print(f"Error cuadrático total: {error}")  

# Graficar resultados  
plt.figure(figsize=(10, 6))  
plt.plot(sizes, list(times.values()), label='Mediciones', color='blue', linewidth=2)  
plt.plot(sizes, c[0] * np.array(sizes) * m + c[1], 'r--', label='Ajuste $O(n \cdot m)$')  # Asegúrate de incluir m aquí  
plt.xlabel('Tamaño del texto (n)')  
plt.ylabel('Tiempo de ejecución (s)')  
plt.title('Análisis de complejidad del algoritmo word_break')  
plt.legend()  
plt.grid()  
plt.show()  