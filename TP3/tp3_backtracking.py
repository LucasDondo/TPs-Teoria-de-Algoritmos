from collections import deque


def clustering_diametro_min(grafo, k):
    vertices = grafo.obtener_vertices()
    vertices.sort(key=lambda v: -len(grafo.adyacentes(v)))

    dist = precomputar_todas_las_distancias(grafo)

    mejor = [[] for _ in range(k)]
    for i, v in enumerate(vertices):
        mejor[i % k].append(v)

    diam_mejor = max(distancia_maxima(cluster, dist) for cluster in mejor)

    mejor, diametro = clustering_bt(
        grafo, vertices, 0, k, mejor, [[] for _ in range(k)], 0, 0, diam_mejor, dist
    )
    return mejor, diametro


def clustering_bt(
    grafo, vertices, i, k, mejor, parcial, usados, diam_parcial, diam_mejor, dist
):
    if i == len(vertices):
        if usados < k or hay_cluster_vacio(parcial):
            return mejor, diam_mejor
        if diam_parcial < diam_mejor:
            return [c.copy() for c in parcial], diam_parcial
        return mejor, diam_mejor

    if diam_parcial >= diam_mejor:
        return mejor, diam_mejor

    v = vertices[i]
    posibles_clusters = [i] if i < k else range(min(usados + 1, k))

    for j in posibles_clusters:
        parcial[j].append(v)
        nuevo_usados = usados if j < usados else usados + 1
        diam_j = distancia_maxima(parcial[j], dist)
        nuevo_diam_parcial = max(diam_parcial, diam_j)

        if nuevo_diam_parcial < diam_mejor:
            candidato, diam_candidato = clustering_bt(
                grafo,
                vertices,
                i + 1,
                k,
                mejor,
                parcial,
                nuevo_usados,
                nuevo_diam_parcial,
                diam_mejor,
                dist,
            )
            if diam_candidato < diam_mejor:
                mejor = candidato
                diam_mejor = diam_candidato

        parcial[j].pop()
    return mejor, diam_mejor


def hay_cluster_vacio(clusters):
    return any(len(c) == 0 for c in clusters)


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
    max_dist = 0
    for i in range(len(cluster)):
        for j in range(i + 1, len(cluster)):
            v, w = cluster[i], cluster[j]
            if w not in dist[v]:
                return float("inf")
            max_dist = max(max_dist, dist[v][w])
    return max_dist

if __name__ == "__main__":
    import sys
    from parser import leer_grafo

    if len(sys.argv) < 3:
        print("Uso: python tp3_backtracking.py <archivo_grafo> <k>")
        sys.exit(1)

    archivo_grafo = sys.argv[1]
    k = int(sys.argv[2])

    grafo = leer_grafo(archivo_grafo)
    print(grafo)
    clusters, diametro = clustering_diametro_min(grafo, k)

    print(f"Clusters encontrados (k={k}):")
    for i, cluster in enumerate(clusters):
        print(f"Cluster {i + 1}: {cluster}")
    print(f"Diámetro mínimo: {diametro}")