import csv
from collections import deque
from grafo import Grafo


def leer_grafo(path_csv):
    """
    Lee un grafo no dirigido y no pesado desde un CSV.
    El CSV debe tener dos columnas, donde cada fila representa una arista.
    Crea y devuelve un objeto Grafo.
    """
    grafo = Grafo(es_dirigido=False)

    with open(path_csv, encoding="utf8") as f:
        reader = csv.reader(f)
        for fila in reader:
            if len(fila) < 2:
                continue
            v, w = fila[0], fila[1]
            if v not in grafo.vertices:
                grafo.agregar_vertice(v)
            if w not in grafo.vertices:
                grafo.agregar_vertice(w)
            grafo.agregar_arista(v, w)
    return grafo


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


def precomputar_todas_las_distancias(grafo):
    dist = {}
    for v in grafo.obtener_vertices():
        dist[v] = bfs_grafo(grafo, v)
    return dist


def distancia_maxima(cluster, dist):
    cluster = list(cluster)  # To support Louvain clusters.
    max_dist = 0
    for i in range(len(cluster)):
        for j in range(i + 1, len(cluster)):
            v, w = cluster[i], cluster[j]
            if w not in dist[v]:
                return float("inf")
            max_dist = max(max_dist, dist[v][w])
    return max_dist
