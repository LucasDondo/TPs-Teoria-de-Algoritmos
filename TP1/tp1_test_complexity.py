from matplotlib import pyplot as plt
import numpy as np
import scipy as sp
import time

from util import time_algorithm
from tp1 import leer_archivo, encontrar_sospechoso

# Leer el conjunto de datos
t, s = leer_archivo("./tests/in/5000-es.txt")

max_n = len(t)
x = np.linspace(10, max_n, min(100, max_n), dtype=int)

# Medir tiempos de ejecución con promedio
def time_algorithm_avg(algorithm, x, data_func, repetitions=20):
    results = {}
    for n in x:
        times = []
        for _ in range(repetitions):
            data = data_func(n)
            start = time.time()
            algorithm(*data)
            end = time.time()
            times.append(end - start)
        results[n] = np.mean(times)  # Promedio de las mediciones
    return results

results = time_algorithm_avg(encontrar_sospechoso, x, lambda n: (t[:n], s))

# Obtener los tiempos medidos
y = [results[i] for i in x]

# Graficar resultados
fig, ax = plt.subplots()
ax.plot(x, y, label="Medición (promedio)", color="blue")

# Ajustar modelo teórico O(n log n)
f_nlogn = lambda x, c1, c2: c1 * x * np.log(x) + c2
c_nlogn, _ = sp.optimize.curve_fit(f_nlogn, x, y)
ax.plot(x, f_nlogn(x, c_nlogn[0], c_nlogn[1]), label=f"Ajuste O(n log n): c1={c_nlogn[0]:.2e}, c2={c_nlogn[1]:.2e}", color="green")

# Ajustar modelo teórico O(n^2)
f_n2 = lambda x, c1, c2: c1 * x**2 + c2
c_n2, _ = sp.optimize.curve_fit(f_n2, x, y)
ax.plot(x, f_n2(x, c_n2[0], c_n2[1]), label=f"Ajuste O(n^2): c1={c_n2[0]:.2e}, c2={c_n2[1]:.2e}", color="red")

# Configurar el gráfico
ax.set_title('Tiempo de ejecución')
ax.set_xlabel('n')
ax.set_ylabel('Tiempo (s)')
ax.set_ylim(0, max(y) * 1.1)
ax.legend()

# Imprimir resultados del ajuste
print(f"Ajuste O(n log n): c1 = {c_nlogn[0]:.2e}, c2 = {c_nlogn[1]:.2e}")
print(f"Ajuste O(n^2): c1 = {c_n2[0]:.2e}, c2 = {c_n2[1]:.2e}")

# Calcular error cuadrático total para ambos modelos
r_nlogn = np.sum((f_nlogn(x, c_nlogn[0], c_nlogn[1]) - y)**2)
r_n2 = np.sum((f_n2(x, c_n2[0], c_n2[1]) - y)**2)
print(f"Error cuadrático total O(n log n): {r_nlogn:.2e}")
print(f"Error cuadrático total O(n^2): {r_n2:.2e}")

plt.show()