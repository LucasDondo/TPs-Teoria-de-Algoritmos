# test_complexity.py  
from random import seed, choice, randrange  
import matplotlib.pyplot as plt  
from concurrent.futures import ProcessPoolExecutor, as_completed  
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
excepciones = {"a", "y", "o"}  # Palabras de excepciones  

def generate_test_cases(num_cases, dictionary, alter=False):  
    """  
    Genera casos de prueba aleatorios para el algoritmo word_break.   
    Si alter es False, solo usa palabras del diccionario.  
    Si alter es True, incluye palabras alteradas.  
    """  
    test_cases = []  

    for _ in range(num_cases):  
        length = randrange(1, 10)  # Longitud de palabras aleatorias entre 1 y 10  
        caso = ''  
        while length > 0:  
            # Elige una longitud aleatoria para la próxima palabra  
            palabra_length = choice(list(dictionary.keys()))  
            if dictionary[palabra_length]:  # Asegurarse que hay palabras de esa longitud  
                palabra = choice(list(dictionary[palabra_length]))  # Elegir una palabra del set  
                caso += palabra  
            
                length -= palabra_length  # Reducir longitud restante  

                if alter and randrange(2) == 0:  # Agregar palabra alterada con cierta probabilidad  
                    palabra_alterada = palabra + choice(['x', 'y', 'z'])  # Alterar añadiendo letras  
                    caso += palabra_alterada  
                    length -= 1  # Reducir longitud restante para la palabra alterada  
        test_cases.append(caso)  

    return test_cases  

def _time_run(algorithm, *args):  
    start = time.time()  
    algorithm(*args)  
    return time.time() - start  

def time_algorithm(algorithm, test_cases, get_args):  
    futures = {}  
    total_times = {len(tc): 0 for tc in test_cases}  # Uso de longitud como clave  

    # Usa un ProcessPoolExecutor para ejecutar las mediciones en paralelo  
    with ProcessPoolExecutor(MAX_WORKERS) as p:  
        for case in test_cases:  
            for _ in range(RUNS_PER_SIZE):  
                futures[p.submit(_time_run, algorithm, *get_args(case))] = case  

        for f in as_completed(futures):  
            result = f.result()  
            case = futures[f]  
            total_times[len(case)] += result  

    return {s: t / RUNS_PER_SIZE for s, t in total_times.items()}  

# Main: Generar datos y medir tiempos  
num_cases = 100   # número de casos de prueba
test_cases = generate_test_cases(num_cases, diccionario, alter=False)  
print(test_cases)

# Ahora medimos el tiempo usando los casos generados  
times = time_algorithm(word_break, test_cases, lambda case: (case, diccionario, excepciones))  

# Ajuste por cuadrados mínimos para O(n * m)  
sizes = list(times.keys())  
A = np.array([[n, 1] for n in sizes])  
b = np.array([times[n] for n in sizes])  

# Resolviendo el sistema de ecuaciones Ax = b  
AtA = np.dot(A.T, A)  
Atb = np.dot(A.T, b)  
c = np.linalg.solve(AtA, Atb)  # Usando numpy para resolver el sistema  

print(f"Ajuste por cuadrados mínimos: c_1 = {c[0]}, c_2 = {c[1]}")  
error = np.sum((np.dot(A, c) - b) ** 2)  # Calcular el error cuadrático  
print(f"Error cuadrático total: {error}")  

# Graficar resultados  
plt.figure(figsize=(10, 6))  
plt.scatter(sizes, list(times.values()), label='Mediciones', color='blue')  
plt.plot(sizes, c[0] * np.array(sizes) + c[1], 'r--', label='Ajuste $O(n \cdot m)$')  
plt.xlabel('Tamaño del texto')  
plt.ylabel('Tiempo de ejecución (s)')  
plt.title('Análisis de complejidad del algoritmo word_break')  
plt.legend()  
plt.grid()  
plt.show()