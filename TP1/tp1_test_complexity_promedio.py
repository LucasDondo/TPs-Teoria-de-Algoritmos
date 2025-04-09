from matplotlib import pyplot as plt
import numpy as np
import scipy as sp

from util import time_algorithm
from tp1 import es_la_rata
from custom_sets_generator import custom_sets_generator

# Parámetros
REPETICIONES = 200
N_TOTAL = 1000  # Tamaño total del dataset a generar
NOMBRE_BASE = "custom_sets/temp_sospechoso"

# Generar archivos de datos
for i in range(REPETICIONES):
    if i % 2 == 0:
        timeframes, timestamps = custom_sets_generator(N_TOTAL, True, False)
    else:
        timeframes, timestamps = custom_sets_generator(N_TOTAL, True, True)

# Definir el rango de tamaños de entrada
min_n = 10
x = np.linspace(min_n, N_TOTAL, min(100, N_TOTAL), dtype=int)

# Calcular tiempo promedio para cada n
y = []

for n in x:
    tiempos_n = []
    for i in range(REPETICIONES):
        t = time_algorithm(es_la_rata, [n], lambda n: (timeframes[:n], timestamps[:n], False))[
            n
        ]
        tiempos_n.append(t)
    y.append(np.mean(tiempos_n))

y = np.array(y)

# Graficar resultados
fig, ax = plt.subplots()
ax.plot(x, y, label="Medición (promedio)", color="blue")


# Ajustes de modelos teóricos
def ajustar_y_graficar(f, nombre, color):
    c, _ = sp.optimize.curve_fit(f, x, y)
    ajuste = f(x, *c)
    ax.plot(x, ajuste, label=f"{nombre}: c1={c[0]:.2e}", color=color)
    return f, c


modelos = {
    "O(n log n)": (lambda x, c1, c2: c1 * x * np.log(x) + c2, "green"),
    "O(n^2)": (lambda x, c1, c2: c1 * x**2 + c2, "red"),
    "O(n^2 log n)": (lambda x, c1, c2: c1 * x**2 * np.log(x) + c2, "orange"),
    "O(n^3)": (lambda x, c1, c2: c1 * x**3 + c2, "purple"),
    "O(n^4)": (lambda x, c1, c2: c1 * x**4 + c2, "black"),
}

coeficientes = {}

for nombre, (modelo, color) in modelos.items():
    f, c = ajustar_y_graficar(modelo, nombre, color)
    coeficientes[nombre] = (f, c)

ax.set_title(f"Tiempo promedio (repeticiones = {REPETICIONES})")
ax.set_xlabel("Tamaño de entrada (n)")
ax.set_ylabel("Tiempo (s)")
ax.set_ylim(0, max(y) * 1.1)
ax.legend()
plt.show()

# Graficar errores absolutos
fig, ax = plt.subplots()

for nombre, (f, c) in coeficientes.items():
    errores = np.abs(f(x, *c) - y)
    r2 = np.sum(errores**2)
    ax.plot(x, errores, label=f"Error {nombre}. R² = {r2:.2e}")

ax.set_title("Error de ajuste")
ax.set_xlabel("Tamaño de entrada (n)")
ax.set_ylabel("Error absoluto (s)")
ax.set_ylim(0, max(errores) * 1.1)
ax.legend()
plt.show()
