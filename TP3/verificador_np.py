from grafo import Grafo
from collections import deque

# Dado un grafo no dirigido y no pesado, un número entero  k  y un valor C, ¿es posible separar los vértices en a lo sumo  k grupos/clusters disjuntos, de tal forma que todo vértice pertenezca a un cluster, y que la distancia máxima dentro de cada cluster sea a lo sumo C?


def verificador_clustering_bajo_diam(grafo: Grafo, k, C, clusters_solucion):
    if len(clusters_solucion) > k:  # a lo sumo k
        return False

    vistos = set()
    for cluster in clusters_solucion:
        for v in cluster:
            if v in vistos:
                return False
            vistos.add(v)  # que aparezcan una unica vez los vertices

    if vistos != set(grafo.obtener_vertices()):  # se incluyen todos los vertices
        return False

    for cluster in clusters_solucion:
        if distancia_maxima(cluster, grafo) > C:
            return False

    return True


def bfs_grafo(grafo, origen):
    """BFS desde un vértice en el grafo, devuelve diccionario de distancias."""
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


def distancia_maxima(cluster, grafo):
    max_dist = 0
    for v in cluster:
        distancias = bfs_grafo(grafo, v)
        for w in cluster:
            if v != w:
                if w not in distancias:
                    return float("inf")
                max_dist = max(max_dist, distancias[w])
    return max_dist
