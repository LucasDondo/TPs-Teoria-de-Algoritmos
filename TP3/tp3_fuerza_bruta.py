from collections import deque
from itertools import product
import sys
from parser import leer_grafo


def bfs_grafo(grafo, origen):
    distancias = {origen: 0}
    visitados = set([origen])
    cola = deque([origen])

    while cola:
        actual = cola.popleft()
        for vecino in grafo.adyacentes(actual):
            if vecino not in visitados:
                distancias[vecino] = distancias[actual] + 1
                visitados.add(vecino)
                cola.append(vecino)
    return distancias


def precomputar_todas_las_distancias(grafo):
    dist = {}
    for v in grafo.obtener_vertices():
        dist[v] = bfs_grafo(grafo, v)
    return dist


def distancia_maxima(cluster, dist):
    max_dist = 0
    for i in range(len(cluster)):
        for j in range(i + 1, len(cluster)):
            v, w = cluster[i], cluster[j]
            if w not in dist[v]:
                return float("inf")
            max_dist = max(max_dist, dist[v][w])
    return max_dist


def hay_cluster_vacio(clusters):
    return any(len(c) == 0 for c in clusters)


def clustering_diametro_min_fuerza_bruta(grafo, k):
    vertices = grafo.obtener_vertices()
    dist = precomputar_todas_las_distancias(grafo)

    mejor = None
    mejor_diametro = float("inf")

    # Todas las asignaciones posibles: cada vértice puede ir a un cluster entre 0 y k-1
    for asignacion in product(range(k), repeat=len(vertices)):
        clusters = [[] for _ in range(k)]
        for idx, cluster_id in enumerate(asignacion):
            clusters[cluster_id].append(vertices[idx])

        if hay_cluster_vacio(clusters):
            continue

        diam = max(distancia_maxima(cluster, dist) for cluster in clusters)
        if diam < mejor_diametro:
            mejor = clusters
            mejor_diametro = diam

    return mejor, mejor_diametro


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python tp3_fuerza_bruta.py <archivo_grafo> <k>")
        sys.exit(1)

    archivo_grafo = sys.argv[1]
    k = int(sys.argv[2])

    grafo = leer_grafo(archivo_grafo)
    print(grafo)

    clusters, diametro = clustering_diametro_min_fuerza_bruta(grafo, k)

    print(f"Clusters encontrados (k={k}):")
    for i, cluster in enumerate(clusters):
        print(f"Cluster {i + 1}: {cluster}")
    print(f"Diámetro mínimo: {diametro}")
