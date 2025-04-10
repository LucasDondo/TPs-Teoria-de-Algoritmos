import matplotlib.pyplot as plt

def plot_heap_evolution(heap_sizes):
    plt.figure(figsize=(10, 6))
    
    # Evolución del tamaño del heap
    plt.plot(heap_sizes, label='Tamaño del Heap')
    
    # Línea de la media
    mean_size = sum(heap_sizes) / len(heap_sizes)
    plt.axhline(y=mean_size, color='r', linestyle='--', label=f'Media: {mean_size:.0f}')
    
    plt.xlabel('Número de timestamps procesados')
    plt.ylabel('Tamaño del heap')
    plt.title('Evolución del tamaño del heap durante la ejecución')
    plt.legend()
    plt.grid(True)
    plt.show()

# Modo de uso:
# Agregar heap_sizes = [] en el código principal
# hacer heap_sizes.append(len(candidatos)) al salir del while