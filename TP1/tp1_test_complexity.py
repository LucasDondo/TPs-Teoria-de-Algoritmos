from matplotlib import pyplot as plt
import numpy as np
import scipy as sp

from util import time_algorithm
from tp1 import leer_archivo, encontrar_sospechoso

x = np.linspace(100, 10000, 100, dtype=int)

t, s = leer_archivo("./tests/in/100-es.txt")

results = time_algorithm(encontrar_sospechoso, x, lambda n: (t[:n], s))

ax: plt.Axes
fig, ax = plt.subplots()
ax.plot(x, [results[i] for i in x], label="Medición")
ax.set_title('Tiempo de ejecución')
ax.set_xlabel('n')
ax.set_ylabel('Tiempo (s)')

ax.set_ylim(0, max([results[n] for n in x]) * 2)

# scipy nos pide una función que recibe primero x y luego los parámetros a ajustar:
f = lambda x, c1, c2: c1 * x * np.log(x) + c2 

c, pcov = sp.optimize.curve_fit(f, x, [results[n] for n in x])

print(f"c_1 = {c[0]}, c_2 = {c[1]}")
r = np.sum((c[0] * x * np.log(x) + c[1] - [results[n] for n in x])**2)
print(f"Error cuadrático total: {r}")

ax.plot(x, f(x, c[0], c[1]), label="Ajuste")
ax.legend()
plt.show()