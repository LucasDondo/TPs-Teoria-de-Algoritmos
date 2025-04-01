from matplotlib import pyplot as plt
import numpy as np
import scipy as sp

from util import time_algorithm
from tp1 import leer_archivo, encontrar_sospechoso

# Leer el conjunto de datos
t, s = leer_archivo("./tests/in/5000-es.txt")

min_n = 10
max_n = len(t)
x = np.linspace(10, max_n, min(100, max_n), dtype=int)

# Definir función para medir tiempos promedio
def time_algorithm_avg(algorithm, sizes, get_args, repetitions=10):
    total_times = {i: 0 for i in sizes}
    for _ in range(repetitions):
        times = time_algorithm(algorithm, sizes, get_args)
        for i in sizes:
            total_times[i] += times[i]
    return {s: t / repetitions for s, t in total_times.items()}

# Medir tiempos de ejecución
y = time_algorithm_avg(encontrar_sospechoso, x, lambda n: (t[:n], s[:n]))
y = np.array([y[n] for n in x])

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

# Ajustar modelo teórico O(n^2 log n)
f_n2logn = lambda x, c1, c2: c1 * x**2 * np.log(x) + c2
c_n2logn, _ = sp.optimize.curve_fit(f_n2logn, x, y)
ax.plot(x, f_n2logn(x, c_n2logn[0], c_n2logn[1]), label=f"Ajuste O(n^2 log n): c1={c_n2logn[0]:.2e}, c2={c_n2logn[1]:.2e}", color="orange")

# Ajustar modelo teórico O(n^3)
f_n3 = lambda x, c1, c2: c1 * x**3 + c2
c_n3, _ = sp.optimize.curve_fit(f_n3, x, y)
ax.plot(x, f_n3(x, c_n3[0], c_n3[1]), label=f"Ajuste O(n^3): c1={c_n3[0]:.2e}, c2={c_n3[1]:.2e}", color="purple")

# Configurar el gráfico
ax.set_title('Tiempo de ejecución')
ax.set_xlabel('Tamaño de la entrada (n)')
ax.set_ylabel('Tiempo (s)')
ax.set_ylim(0, max(y) * 1.1)
ax.legend()

# Imprimir resultados del ajuste
print(f"Ajuste O(n log n): c1 = {c_nlogn[0]:.2e}, c2 = {c_nlogn[1]:.2e}")
print(f"Ajuste O(n^2): c1 = {c_n2[0]:.2e}, c2 = {c_n2[1]:.2e}")
print(f"Ajuste O(n^2 log n): c1 = {c_n2logn[0]:.2e}, c2 = {c_n2logn[1]:.2e}")
print(f"Ajuste O(n^3): c1 = {c_n3[0]:.2e}, c2 = {c_n3[1]:.2e}")

# Calcular error cuadrático total para todos los modelos
r_nlogn = np.sum((f_nlogn(x, c_nlogn[0], c_nlogn[1]) - y)**2)
r_n2 = np.sum((f_n2(x, c_n2[0], c_n2[1]) - y)**2)
r_n2logn = np.sum((f_n2logn(x, c_n2logn[0], c_n2logn[1]) - y)**2)
r_n3 = np.sum((f_n3(x, c_n3[0], c_n3[1]) - y)**2)
print(f"Error cuadrático total O(n log n): {r_nlogn:.2e}")
print(f"Error cuadrático total O(n^2): {r_n2:.2e}")
print(f"Error cuadrático total O(n^2 log n): {r_n2logn:.2e}")
print(f"Error cuadrático total O(n^3): {r_n3:.2e}")

plt.show()