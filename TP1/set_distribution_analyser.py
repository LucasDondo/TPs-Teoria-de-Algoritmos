import matplotlib.pyplot as plt
import numpy as np

def plot_distribucion_intervalos(I):
    # Convertir a arrays numpy para operaciones vectorizadas
    t = np.array([x[0] for x in I])
    e = np.array([x[1] for x in I])
    lim_inf = t - e
    lim_sup = t + e
    
    # Configurar el gráfico
    plt.figure(figsize=(14, 6))
    
    # Gráfico 1: Centros y márgenes
    plt.subplot(1, 2, 1)
    plt.scatter(t, e, alpha=0.6, color='blue')
    plt.title('Distribución de Centros (t) y Márgenes (e)')
    plt.xlabel('Centro (t)')
    plt.ylabel('Margen (e)')
    plt.grid(True)
    
    # Gráfico 2: Límites de intervalos
    plt.subplot(1, 2, 2)
    for i in range(len(t)):
        plt.plot([lim_inf[i], lim_sup[i]], [i, i], color='red', alpha=0.4)
    plt.title('Límites de Intervalos (t-e a t+e)')
    plt.xlabel('Rango del intervalo')
    plt.ylabel('Índice del intervalo')
    plt.grid(True)
    
    plt.tight_layout()
    plt.show()

    # Estadísticas adicionales
    print(f"\nEstadísticas de los intervalos:")
    print(f"- Centro promedio (t): {np.mean(t):.2f} ± {np.std(t):.2f}")
    print(f"- Margen promedio (e): {np.mean(e):.2f} ± {np.std(e):.2f}")
    print(f"- Solapamiento promedio: {np.mean(lim_sup - lim_inf):.2f} unidades")
    print(f"- Máximo solapamiento simultáneo: {max(np.sum((lim_inf <= t[:, None]) & (t[:, None] <= lim_sup), axis=1))} intervalos")

# Ejemplo de uso
from custom_sets_generator import custom_sets_generator
I, _ = custom_sets_generator(1000, True, False)
plot_distribucion_intervalos(I)