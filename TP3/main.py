from parser import leer_grafo
from tp3_backtracking import clustering_diametro_min

archivo = "archivos_prueba/10_3.txt"
k = 5  # o el valor que quieras probar

grafo = leer_grafo(archivo)
clusters, diametro = clustering_diametro_min(grafo, k)


print(f"{archivo.split('/')[-1]} {k}")
print("Asignación:")
for i, cluster in enumerate(clusters):
    print(f"Cluster {i} : {cluster}")
print(f"Maxima distancia dentro del cluster: {diametro}")
