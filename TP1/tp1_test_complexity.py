from matplotlib import pyplot as plt
import numpy as np
import scipy as sp

from util import time_algorithm
from tp1 import encontrar_sospechoso
from parseo import leer_archivo
from get_timestamps import get_timestamps

# Leer el conjunto de datos
I, S = get_timestamps("sets/in/5000-es.txt")

min_n = 10
max_n = len(I)
x = np.linspace(10, max_n, min(100, max_n), dtype=int)

# Medir tiempos de ejecución
y = time_algorithm(encontrar_sospechoso, x, lambda n: (I[:n], S[:n]))
y = np.array([y[n] for n in x])

# Graficar resultados
fig, ax = plt.subplots()
ax.plot(x, y, label="Medición (promedio)", color="blue")

# Ajustar modelo teórico O(n log n)
f_nlogn = lambda x, c1, c2: c1 * x * np.log(x) + c2
c_nlogn, _ = sp.optimize.curve_fit(f_nlogn, x, y)
ax.plot(
    x,
    f_nlogn(x, c_nlogn[0], c_nlogn[1]),
    label=f"Ajuste O(n log n): c1={c_nlogn[0]:.2e}, c2={c_nlogn[1]:.2e}",
    color="green",
)

# Ajustar modelo teórico O(n^2)
f_n2 = lambda x, c1, c2: c1 * x**2 + c2
c_n2, _ = sp.optimize.curve_fit(f_n2, x, y)
ax.plot(
    x,
    f_n2(x, c_n2[0], c_n2[1]),
    label=f"Ajuste O(n^2): c1={c_n2[0]:.2e}, c2={c_n2[1]:.2e}",
    color="red",
)

# Ajustar modelo teórico O(n^2 log n)
f_n2logn = lambda x, c1, c2: c1 * x**2 * np.log(x) + c2
c_n2logn, _ = sp.optimize.curve_fit(f_n2logn, x, y)
ax.plot(
    x,
    f_n2logn(x, c_n2logn[0], c_n2logn[1]),
    label=f"Ajuste O(n^2 log n): c1={c_n2logn[0]:.2e}, c2={c_n2logn[1]:.2e}",
    color="orange",
)

# Ajustar modelo teórico O(n^3)
f_n3 = lambda x, c1, c2: c1 * x**3 + c2
c_n3, _ = sp.optimize.curve_fit(f_n3, x, y)
ax.plot(
    x,
    f_n3(x, c_n3[0], c_n3[1]),
    label=f"Ajuste O(n^3): c1={c_n3[0]:.2e}, c2={c_n3[1]:.2e}",
    color="purple",
)

# Ajustar modelo teórico O(n^4)
f_n4 = lambda x, c1, c2: c1 * x**4 + c2
c_n4, _ = sp.optimize.curve_fit(f_n4, x, y)
ax.plot(
    x,
    f_n4(x, c_n4[0], c_n4[1]),
    label=f"Ajuste O(n^4): c1={c_n4[0]:.2e}, c2={c_n4[1]:.2e}",
    color="black",
)

# Configurar el gráfico
ax.set_title("Tiempo de ejecución")
ax.set_xlabel("Tamaño de la entrada (n)")
ax.set_ylabel("Tiempo (s)")
ax.set_ylim(0, max(y) * 1.1)
ax.legend()
plt.show()

# Calcular error cuadrático total para todos los modelos
errors_nlogn = np.abs(f_nlogn(x, c_nlogn[0], c_nlogn[1]) - y)
errors_n2 = np.abs(f_n2(x, c_n2[0], c_n2[1]) - y)
errors_n2logn = np.abs(f_n2logn(x, c_n2logn[0], c_n2logn[1]) - y)
errors_n3 = np.abs(f_n3(x, c_n3[0], c_n3[1]) - y)
errors_n4 = np.abs(f_n4(x, c_n4[0], c_n4[1]) - y)

# Calcular R^2 para cada modelo
r_nlogn = np.sum(np.power(errors_nlogn, 2))
r_n2 = np.sum(np.power(errors_n2, 2))
r_n2logn = np.sum(np.power(errors_n2logn, 2))
r_n3 = np.sum(np.power(errors_n3, 2))
r_n4 = np.sum(np.power(errors_n4, 2))

# Grafico de errores
ax: plt.Axes
fig, ax = plt.subplots()
ax.plot(
    x,
    errors_nlogn,
    label="Error O(n log n). R^2 = {:.2e}".format(r_nlogn),
    color="green",
)
ax.plot(x, errors_n2, label="Error O(n^2). R^2 = {:.2e}".format(r_n2), color="red")
ax.plot(
    x,
    errors_n2logn,
    label="Error O(n^2 log n). R^2 = {:.2e}".format(r_n2logn),
    color="orange",
)
ax.plot(x, errors_n3, label="Error O(n^3). R^2 = {:.2e}".format(r_n3), color="purple")
ax.plot(x, errors_n4, label="Error O(n^4). R^2 = {:.2e}".format(r_n4), color="black")
ax.set_title("Error de ajuste")
ax.set_xlabel("Tamaño de la entrada (n)")
ax.set_ylabel("Error absoluto (s)")
ax.set_ylim(0, max(np.abs(f_nlogn(x, c_nlogn[0], c_nlogn[1]) - y)) * 1.1)
ax.legend()
plt.show()
