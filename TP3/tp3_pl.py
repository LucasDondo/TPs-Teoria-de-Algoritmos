import pulp
from collections import deque
import sys
from parser import leer_grafo


def bfs_distancias(grafo, origen):
    dist = {origen: 0}
    visitados = set([origen])
    cola = deque([origen])

    while cola:
        actual = cola.popleft()
        for vecino in grafo.adyacentes(actual):
            if vecino not in visitados:
                dist[vecino] = dist[actual] + 1
                visitados.add(vecino)
                cola.append(vecino)
    return dist


def calcular_todas_las_distancias(grafo):
    distancias = {}
    for v in grafo.obtener_vertices():
        distancias[v] = bfs_distancias(grafo, v)
    return distancias


def clustering_diametro_maximo_pulp(grafo, k):
    vertices = grafo.obtener_vertices()
    n = len(vertices)
    distancias = calcular_todas_las_distancias(grafo)

    # Crear el modelo
    problem = pulp.LpProblem("ClusteringConDiametroMaximo", pulp.LpMinimize)

    # Variables binarias x[i][j]: vértice i en cluster j
    x = pulp.LpVariable.dicts(
        "x", ((i, j) for i in vertices for j in range(k)), cat="Binary"
    )

    # Variable continua y: diámetro máximo
    y = pulp.LpVariable("y", lowBound=0, cat="Continuous")

    # Función objetivo
    problem += y

    # Restricción: cada vértice en un único cluster
    for i in vertices:
        problem += pulp.lpSum(x[i, j] for j in range(k)) == 1

    # Restricciones de diámetro (solo para u < v)
    for j in range(k):
        for i in range(n):
            for m in range(i + 1, n):
                u, v = vertices[i], vertices[m]
                if v in distancias[u]:  # ignorar pares no conectados
                    d = distancias[u][v]
                    problem += y >= d * (x[u, j] + x[v, j] - 1)

    # Resolver
    problem.solve(pulp.PULP_CBC_CMD(msg=0))

    # Armar la solución
    clusters = [[] for _ in range(k)]
    for i in vertices:
        for j in range(k):
            if pulp.value(x[i, j]) == 1:
                clusters[j].append(i)
                break

    diametro_max = pulp.value(y)
    return clusters, diametro_max

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python tp3_pl.py <archivo_grafo> <k>")
        sys.exit(1)

    archivo_grafo = sys.argv[1]
    k = int(sys.argv[2])

    grafo = leer_grafo(archivo_grafo)
    clusters, diametro = clustering_diametro_maximo_pulp(grafo, k)

    print(f"Clusters encontrados (k={k}):")
    for i, cluster in enumerate(clusters):
        print(f"Cluster {i + 1}: {cluster}")
    print(f"Diámetro mínimo: {diametro}")